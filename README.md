# SSDC distribuido — Proyecto Fin de Curso (Aplicaciones Distribuidas)
 
Evolución del **Sistema de Selección Docente y Convocatorias (SSDC)** de la Universidad Técnica Estatal de Quevedo (UTEQ) hacia una arquitectura distribuida. El SSDC nació como proyecto de la asignatura Aplicaciones Web (monolito en capas con Angular, Spring Boot y PostgreSQL); en este periodo se rediseña como sistema distribuido.
 
- **Asignatura:** Aplicaciones Distribuidas (ISR-701), Carrera de Software, 7.º semestre, paralelo A
- **Docente:** Gleiston C. Guerrero-Ulloa, PhD
- **Periodo:** SPA 2026–2027
- **Entrega actual:** TA-PFC-E2 — Arquitectura de microservicios, API REST y contenerización (Semana 6), versión 2.0 
## Integrantes y roles (equipo CHRS)
 
| Integrante | Usuario de GitHub | Rol |
|---|---|---|
| Silva Triviño John Jairo | Johnst2000 | Líder de Desarrollo |
| Herrera Barco Humberto Aldair | aldhair00 | Responsable de Documentación |
| Reinoso Vélez Eduardo David | ereinosov | Arquitecto |
| Calderón Saltos Joseph Alexander | JosephACS | Responsable de Calidad |
 
## Estructura del repositorio
 
```
/docker-compose.yml  orquestación de los servicios (variables en .env.example)
/src/                servicios: gateway, identidad, convocatorias, notificaciones y plantilla-java
/api/                contrato openapi.yaml (OpenAPI 3.0.3)
/docs/               documento LaTeX (.tex, .bib), figuras y PDF compilado
/docs/contrato-integracion.md  valores que comparten los servicios
/docs/adr/           registros de decisiones de arquitectura (ADR)
/docs/diagramas/     diagramas editables (.drawio)
/evidencias/         acta o encuesta, fotografías y capturas
BITACORA.md          registro de las sesiones de trabajo
README.md            este archivo
```
 
## GA-TL-03: carpeta de cada integrante

Actividad individual de la Semana 6. Cada integrante trabaja en su carpeta, con su propio README.

| Integrante | Carpeta |
|---|---|
| Silva Triviño John Jairo | `docs/john-silva/` |
| Herrera Barco Humberto Aldair | `docs/humberto-herrera/` |
| Reinoso Vélez Eduardo David | `docs/eduardo-reinoso/` |
| Calderón Saltos Joseph Alexander | `docs/joseph-calderon/` |
 
## Cómo compilar el documento
 
- **Compilador:** pdfLaTeX con biblatex y biber (TeX Live o MiKTeX; paquetes: biblatex, csquotes, babel, tabularx, booktabs, graphicx).
- **Archivo principal:** `docs/main.tex`
- **Orden de comandos**, desde la carpeta `docs/`:
```
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

## Cómo ejecutar el sistema (E2)

Requisitos: Docker Desktop abierto (con Compose) y Git. Los comandos de prueba están escritos para Windows PowerShell; en Linux o macOS se usa `curl` en vez de `curl.exe` y una variable de shell en vez de `$t`.

1. Clonar el repositorio:

```
git clone https://github.com/Johnst2000/pfc-ssdc-distribuido.git
cd pfc-ssdc-distribuido
```

2. Crear el archivo `.env` a partir de la plantilla y completar **todas** las variables con valores propios (bases de datos, RabbitMQ y el usuario administrador `ADMIN_USUARIO` / `ADMIN_CLAVE`). El `.env` está en `.gitignore` y no se sube:

```
Copy-Item .env.example .env
```

3. Construir y levantar todo (la primera vez compila las imágenes y tarda unos minutos):

```
docker compose up --build -d
docker compose ps -a
```

Se levantan ocho contenedores. Siete quedan en estado `healthy` y `rabbitmq-init` termina con código 0 después de crear el exchange y las colas.

| Contenedor | Función | Puerto en el equipo |
|---|---|---|
| `ssdc-gateway` | API Gateway, único punto de entrada | 8000 |
| `ssdc-identidad` | Login y emisión de tokens JWT | solo red interna (8001) |
| `ssdc-convocatorias` | Convocatorias y publicación de eventos | solo red interna (8002) |
| `ssdc-notificaciones` | Consume eventos y lista avisos | solo red interna (8003) |
| `ssdc-db-identidad`, `ssdc-db-convocatorias` | PostgreSQL 16, una por servicio | solo red interna |
| `ssdc-rabbitmq` | Broker de mensajes | panel en `127.0.0.1:15672` |
| `ssdc-rabbitmq-init` | Carga exchange, colas y DLQ y termina | ninguno |

### Probar el sistema por el gateway

Sin token, la solicitud se rechaza (401 `application/problem+json`, error `no-autenticado`):

```
curl.exe -i http://localhost:8000/api/v1/convocatorias
```

Iniciar sesión con el usuario del `.env` y guardar el token:

```
$r = Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/v1/auth/login -ContentType "application/json" -Body '{"usuario":"TU_ADMIN_USUARIO","clave":"TU_ADMIN_CLAVE"}'
$t = $r.accessToken
```

Con token, listar y publicar la convocatoria 1 (pasa a `publicada` y se emite el evento). Si ya estaba publicada, responde 409 `ya-publicada`; para repetir la prueba desde cero se usa `docker compose down -v` (ver más abajo):

```
curl.exe -H "Authorization: Bearer $t" http://localhost:8000/api/v1/convocatorias
curl.exe -X POST -H "Authorization: Bearer $t" http://localhost:8000/api/v1/convocatorias/1/publicar
```

Comprobar que `notificaciones` recibió el aviso. El aviso viaja por RabbitMQ y llega un instante después de publicar: si la lista sale vacía, se repite el comando al cabo de un segundo:

```
curl.exe -H "Authorization: Bearer $t" http://localhost:8000/api/v1/notificaciones
```

Servicio caído: detener `notificaciones` y repetir la consulta. El gateway responde 503 con el error `servicio-no-disponible`. Luego se vuelve a levantar:

```
docker stop ssdc-notificaciones
curl.exe -i -H "Authorization: Bearer $t" http://localhost:8000/api/v1/notificaciones
docker start ssdc-notificaciones
```

### Detener

```
docker compose down        # conserva los datos
docker compose down -v     # borra los volúmenes; las convocatorias vuelven a `borrador`
```

Los avisos de `notificaciones` están en memoria y se pierden al reiniciar ese servicio. Las pruebas unitarias de `convocatorias` y `notificaciones` se ejecutan con `mvn test` dentro de `src/<servicio>` (requiere JDK 25 y Maven). El contrato `api/openapi.yaml` se valida pegándolo en <https://editor.swagger.io>. Lo que se probó y lo que no está en la sección 26 del documento.

## Video

**TA-PFC-E2** (5 a 7 minutos, los cuatro integrantes, con la prueba de concepto desde `docker compose up`):

**ENLACE PENDIENTE: lo coloca aquí el último integrante en terminar su parte, antes del cierre del 5 de diciembre de 2026, 23:59.**

Entrega anterior, TA-PFC-E1: https://youtu.be/Z0cmPRDRGAY

## Evidencias

- Entrevistas (audio): `evidencias/Decano.m4a`, `evidencias/Coordinadora p1.m4a`, `evidencias/Coordinadora p2.m4a`
- Sesiones de diseño y bosquejos (fotografías): `evidencias/sesion-diseno-1-bosquejo-2026-11-21.jpeg`, `evidencias/sesion-diseno-2-c4-nivel2-2026-11-21.jpeg`, `evidencias/bosquejo-arquitectura-1-2026-11-20.jpg`, `evidencias/bosquejo-descomposicion-2026-12-04.jpg`
- Capturas de E1 (esqueleto): `evidencias/01-` a `03-`
- Capturas de E2: `evidencias/04-` a `27-`: compose saludable, RabbitMQ, pruebas de cada servicio, pruebas de extremo a extremo por el gateway (401 sin token, login, llamada con token, 503) y validación del `openapi.yaml` en Swagger Editor

## Seguridad

Este repositorio no contiene contraseñas, tokens, claves ni datos personales. La configuración sensible se entrega por variables de entorno en un `.env` que no se sube; `.env.example` solo tiene los nombres.
