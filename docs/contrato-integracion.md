# Contrato de integración de E2

Valores que comparten los servicios del SSDC distribuido. Cada integrante construye su pieza contra este documento y no necesita esperar a los demás. Hasta que exista `api/openapi.yaml`, este documento manda; después manda el OpenAPI y este se actualiza para coincidir.

Responsable: Eduardo Reinoso (Arquitecto). Cualquier cambio se avisa al grupo antes de subirlo.

## 1. Servicios, puertos y bases de datos

| Servicio | Puerto interno | Base de datos | Estado en E2 |
|---|---|---|---|
| gateway | 8000 | no tiene | se implementa |
| identidad | 8001 | `db-identidad` | se implementa |
| convocatorias | 8002 | `db-convocatorias` | se implementa |
| notificaciones | 8003 | no tiene | se implementa |
| postulaciones | 8004 | `db-postulaciones` | planeado |
| evaluacion | 8005 | `db-evaluacion` | planeado |
| auditoria | 8006 | `db-auditoria` | planeado |
| ia | 8007 | no tiene | planeado |
| rabbitmq | 5672 (panel 15672) | no tiene | se implementa |

- Red interna de Docker única: `ssdc-red`. Cada servicio se llama por su nombre (`http://convocatorias:8002`).
- PostgreSQL 16, un contenedor por base, puerto interno 5432. Ninguna base se publica al host.
- Al host solo salen el gateway (`8000`) y el panel de RabbitMQ (`15672`).
- Ningún servicio lee la base de otro. Los datos de otro servicio se piden por su API o llegan por evento.

## 2. Variables de entorno (solo nombres, sin valores)

El archivo `.env` va en la raíz, está en `.gitignore` y nunca se sube. `.env.example` lleva estos nombres con valores de ejemplo vacíos o falsos.

**Compartidas por todo servicio con base de datos** (el compose las toma del `.env` raíz y las pasa con estos nombres):

| Variable | Significado |
|---|---|
| `PORT` | puerto del servicio (tabla 1) |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | conexión a su base |

**Variables del `.env` raíz** (las usa el compose para armar las anteriores):

| Variable | Usada por |
|---|---|
| `DB_IDENTIDAD_NAME`, `DB_IDENTIDAD_USER`, `DB_IDENTIDAD_PASSWORD` | `db-identidad` e `identidad` |
| `DB_CONVOCATORIAS_NAME`, `DB_CONVOCATORIAS_USER`, `DB_CONVOCATORIAS_PASSWORD` | `db-convocatorias` y `convocatorias` |
| `RABBITMQ_USER`, `RABBITMQ_PASSWORD` | broker, `convocatorias`, `notificaciones` |
| `ADMIN_USUARIO`, `ADMIN_CLAVE` | `identidad` crea este usuario al arrancar |

**Por servicio:**

| Servicio | Variables |
|---|---|
| identidad | `JWT_ISSUER` (`ssdc-identidad`), `JWT_ACCESS_MINUTES` (`15`), `JWT_REFRESH_DAYS` (`7`) |
| convocatorias, notificaciones | `RABBITMQ_HOST` (`rabbitmq`), `RABBITMQ_PORT` (`5672`), `RABBITMQ_USER`, `RABBITMQ_PASSWORD` |
| gateway | `JWT_ISSUER`, `IDENTIDAD_URL`, `CONVOCATORIAS_URL`, `NOTIFICACIONES_URL`, `POSTULACIONES_URL`, `EVALUACION_URL`, `AUDITORIA_URL`, `IA_URL`, `TIMEOUT_SEGUNDOS` (`3`), `CB_FALLOS` (`5`), `CB_VENTANA_SEGUNDOS` (`30`), `CB_PRUEBA_SEGUNDOS` (`15`), `LIMITE_POR_MINUTO` (`60`), `LIMITE_LOGIN_POR_MINUTO` (`10`) |

Las claves del JWT no son variables: `identidad` las genera la primera vez que arranca y las guarda en el volumen `identidad-claves` (`/claves`). Nada de claves en el repositorio.

## 3. Autenticación (JWT)

| Aspecto | Valor |
|---|---|
| Algoritmo | RS256. Firma `identidad` con su clave privada; el gateway verifica con la pública |
| Claims | `iss` (`ssdc-identidad`), `sub` (id del usuario), `rol`, `iat`, `exp`, `jti` |
| Roles | `ADMINISTRADOR`, `REVISOR`, `EVALUADOR`, `POSTULANTE` |
| Vida del token de acceso | 15 minutos |
| Vida del refresh | 7 días. Se guarda solo su hash en la base. Al usarlo se emite uno nuevo y el anterior queda revocado |
| Contraseñas | bcrypt |
| Clave pública | `GET /api/v1/auth/public-key` (solo la consulta el gateway, por la red interna) |
| Verificación en el gateway | acepta únicamente RS256; valida firma, `iss` y `exp`. Cualquier otro algoritmo (incluido `none`) se rechaza con `token-invalido` |
| Gateway al iniciar | pide la clave pública a `identidad`, reintenta cada 2 s hasta 60 s. Si no la obtiene, las rutas protegidas responden 503 hasta que la tenga |

Después de verificar el token, el gateway pasa a los servicios estas cabeceras. Antes de escribirlas, **descarta cualquier `X-Usuario-*` que traiga la solicitud del cliente**, para que nadie se haga pasar por otro usuario. Los servicios confían en ellas porque solo el gateway es alcanzable desde fuera:

| Cabecera | Contenido |
|---|---|
| `X-Request-Id` | identificador de la solicitud (lo genera el gateway si no viene) |
| `X-Usuario-Id` | el `sub` del token |
| `X-Usuario-Rol` | el `rol` del token |

## 4. Tabla de rutas del gateway

| Ruta externa | Método | Servicio destino | Ruta interna | Acceso |
|---|---|---|---|---|
| `/api/v1/auth/login` | POST | identidad | igual | pública |
| `/api/v1/auth/refresh` | POST | identidad | igual | pública |
| `/api/v1/auth/public-key` | GET | identidad | igual | interna: el gateway no la publica; la consulta directo en `http://identidad:8001` |
| `/api/v1/convocatorias` | GET | convocatorias | igual | cualquier rol autenticado |
| `/api/v1/convocatorias/{id}` | GET | convocatorias | igual | cualquier rol autenticado |
| `/api/v1/convocatorias/{id}/publicar` | POST | convocatorias | igual | `REVISOR`, `ADMINISTRADOR` |
| `/api/v1/notificaciones` | GET | notificaciones | igual | `REVISOR`, `ADMINISTRADOR` |
| `/api/v1/postulaciones` | POST | postulaciones | igual | `POSTULANTE` |
| `/api/v1/postulaciones` | GET | postulaciones | igual | cualquier rol autenticado (el servicio filtra por `X-Usuario-Id` si el rol es `POSTULANTE`) |
| `/api/v1/postulaciones/{id}` | GET | postulaciones | igual | cualquier rol autenticado (`POSTULANTE` solo la suya) |
| `/api/v1/postulaciones/{id}/estado` | PUT | postulaciones | igual | `EVALUADOR` |
| `/api/v1/postulaciones/{id}/historial` | GET | postulaciones | igual | cualquier rol autenticado (`POSTULANTE` solo el suyo) |
| `/api/v1/evaluaciones/**` | todos | evaluacion | igual | `EVALUADOR`, `ADMINISTRADOR` |
| `/api/v1/auditoria/**` | GET | auditoria | igual | `ADMINISTRADOR` |
| `/api/v1/ia/**` | POST | ia | igual | `REVISOR`, `ADMINISTRADOR` |

Las rutas de los servicios planeados existen en el gateway. Mientras el servicio no exista, responden 503 con el error `servicio-no-disponible`.

`GET /health` de cada servicio no pasa por el gateway: lo usa Docker. El gateway tiene además su propio `GET /health`.

## 5. Endpoints de la prueba de concepto

### identidad

`POST /api/v1/auth/login`

```json
{ "usuario": "admin", "clave": "..." }
```

Respuesta 200:

```json
{ "accessToken": "eyJ...", "refreshToken": "eyJ...", "tokenType": "Bearer", "expiresIn": 900 }
```

Errores: 401 `credenciales-invalidas`, 429 `limite-superado`.

`POST /api/v1/auth/refresh`

```json
{ "refreshToken": "eyJ..." }
```

Respuesta 200: igual que el login. Error: 401 `refresh-invalido` (vencido, revocado o desconocido).

`GET /api/v1/auth/public-key`, respuesta 200:

```json
{ "alg": "RS256", "kid": "ssdc-1", "pem": "-----BEGIN PUBLIC KEY-----\n...\n-----END PUBLIC KEY-----\n" }
```

Tablas mínimas de `db-identidad`:

| Tabla | Columnas |
|---|---|
| `usuarios` | `id` (uuid), `usuario` (único), `clave_hash`, `rol`, `activo`, `creado_en` |
| `refresh_tokens` | `jti` (uuid), `usuario_id`, `hash`, `expira_en`, `revocado` |

### convocatorias

`GET /api/v1/convocatorias?page=1&size=10` (`page` desde 1; `size` por defecto 10, máximo 50). Respuesta 200:

```json
{
  "items": [ { "id": 1, "titulo": "Convocatoria de ejemplo - Software", "estado": "borrador" } ],
  "page": 1, "size": 10, "total": 2
}
```

`GET /api/v1/convocatorias/{id}`. Respuesta 200:

```json
{ "id": 1, "titulo": "Convocatoria de ejemplo - Software", "estado": "borrador" }
```

Error: 404 `no-encontrado`. Es el endpoint con el que otro servicio consulta una convocatoria sin acceder a la base de `convocatorias`: `postulaciones` lo usa para comprobar que la convocatoria existe y está `publicada` antes de aceptar una postulación.

`POST /api/v1/convocatorias/{id}/publicar` (sin cuerpo). Respuesta 200:

```json
{ "convocatoria": { "id": 1, "titulo": "Convocatoria de ejemplo - Software", "estado": "publicada" }, "evento": "publicado" }
```

Errores: 404 `no-encontrado`, 409 `ya-publicada`, 503 `broker-no-disponible`. Si el evento no se puede publicar en RabbitMQ, la convocatoria **no cambia de estado** y se responde 503: no se presenta como exitosa una operación que no se completó.

Tabla mínima de `db-convocatorias`: `convocatorias` con `id`, `titulo`, `estado` (`borrador` o `publicada`), `publicada_en`. Datos iniciales: las dos convocatorias de ejemplo del esqueleto de E1, en estado `borrador`.

### notificaciones

`GET /api/v1/notificaciones?page=1&size=10`. Respuesta 200:

```json
{
  "items": [ { "eventId": "...", "tipo": "ConvocatoriaPublicada", "convocatoriaId": 1, "titulo": "...", "recibidoEn": "2026-12-03T15:04:05Z" } ],
  "page": 1, "size": 10, "total": 1
}
```

Se guardan en memoria (el servicio no tiene base de datos).

### health de todo servicio

`GET /health` responde 200 con `{ "servicio": "<nombre>", "estado": "ok" }`. En el compose, el healthcheck usa `wget -q -O /dev/null http://localhost:<puerto>/health`, porque la imagen `eclipse-temurin:25-jre-alpine` trae `wget` (BusyBox) y no `curl`.

## 6. Formato único de errores (RFC 9457)

Content-Type `application/problem+json`. Las fechas y horas de toda la API van en ISO 8601, en UTC y con sufijo `Z`. Ejemplo:

```json
{
  "type": "/errores/servicio-no-disponible",
  "title": "Servicio no disponible",
  "status": 503,
  "detail": "El servicio convocatorias no responde. Intente de nuevo en unos segundos.",
  "instance": "/api/v1/convocatorias"
}
```

| `type` | Estado | Cuándo |
|---|---|---|
| `/errores/no-autenticado` | 401 | falta el token |
| `/errores/token-invalido` | 401 | token vencido, mal firmado o malformado |
| `/errores/credenciales-invalidas` | 401 | login incorrecto |
| `/errores/refresh-invalido` | 401 | refresh vencido o revocado |
| `/errores/prohibido` | 403 | el rol no tiene acceso a la ruta |
| `/errores/no-encontrado` | 404 | el recurso no existe |
| `/errores/ya-publicada` | 409 | la convocatoria ya estaba publicada |
| `/errores/postulacion-duplicada` | 409 | el usuario ya tiene una postulación en esa convocatoria (planeado, `postulaciones`) |
| `/errores/transicion-invalida` | 409 | el cambio de estado de la postulación no respeta el orden (planeado, `postulaciones`) |
| `/errores/validacion` | 422 | cuerpo o parámetros inválidos. Se agrega el miembro `errores`: lista de `{ "campo", "motivo" }`. Cada servicio devuelve este formato con `ProblemDetail` de Spring y un `@RestControllerAdvice` que cubre también los errores de validación |
| `/errores/limite-superado` | 429 | demasiadas solicitudes (con `Retry-After`) |
| `/errores/broker-no-disponible` | 503 | RabbitMQ no responde al publicar |
| `/errores/servicio-no-disponible` | 503 | el servicio destino no responde o el circuito está abierto (con `Retry-After`) |

## 7. Evento de RabbitMQ

| Elemento | Valor |
|---|---|
| Exchange | `ssdc.eventos`, tipo `topic`, durable |
| Clave de enrutamiento | `convocatoria.publicada` |
| Cola del consumidor | `notificaciones.convocatoria-publicada`, durable |
| Cola de fallidos | `notificaciones.convocatoria-publicada.dlq`, vía el exchange `ssdc.eventos.dlx` |
| Quién crea esto | el contenedor `rabbitmq-init` al levantar el compose: importa `definitions.json` por la API del broker (`POST /api/definitions`). El archivo no lleva usuarios ni contraseñas; el usuario del broker sale de `RABBITMQ_USER` y `RABBITMQ_PASSWORD`. Lo prepara John. Así la cola existe aunque `notificaciones` esté caída cuando se publica |
| Publicación | mensajes persistentes, con confirmación del broker |
| Verificación de la carga | John comprueba en el panel (puerto `15672`) que el exchange y las colas existen tras arrancar y que el usuario de `RABBITMQ_*` sigue pudiendo entrar |
| Consumo | confirmación manual (`ack`). Tres intentos con 1 s de espera; si falla, `reject` sin reencolar y el mensaje pasa a la cola de fallidos |
| Entrega | al menos una vez. El consumidor ignora un `eventId` que ya procesó |

Cuerpo:

```json
{
  "eventId": "3f1c2e8a-9b0d-4a77-8a5e-2c1d6f0b7e11",
  "tipo": "ConvocatoriaPublicada",
  "version": 1,
  "ocurridoEn": "2026-12-03T15:04:05Z",
  "datos": { "convocatoriaId": 1, "titulo": "Convocatoria de ejemplo - Software" }
}
```

Eventos del diseño completo. Solo `convocatoria.publicada` se implementa en E2; los demás usan el mismo exchange y el mismo envoltorio (`eventId`, `tipo`, `version`, `ocurridoEn`, `datos`) y quedan planeados:

| Clave de enrutamiento | Productor | Consumidores | `datos` | Estado |
|---|---|---|---|---|
| `convocatoria.publicada` | convocatorias | notificaciones, auditoria | `convocatoriaId`, `titulo` | implementado (consume notificaciones) |
| `postulacion.recibida` | postulaciones | notificaciones, auditoria | `postulacionId`, `convocatoriaId` | planeado |
| `postulacion.estado-cambiado` | postulaciones | notificaciones, auditoria | `postulacionId`, `convocatoriaId`, `estadoAnterior`, `estadoNuevo`, `responsableId`, `motivo` (puede ir vacío) | planeado |
| `evaluacion.puntaje-cambiado` | evaluacion | auditoria | `postulacionId`, `convocatoriaId`, `criterio`, `valorAnterior`, `valorNuevo`, `responsableId`, `motivo` | planeado |
| `evaluacion.terminada` | evaluacion | notificaciones, auditoria | `postulacionId`, `convocatoriaId`, `puntajeTotal` | planeado |

Para que `auditoria` guarde los cinco datos de RNF-04, el responsable y el motivo viajan dentro de `datos`; la fecha y la hora son `ocurridoEn` y el valor anterior y el nuevo salen de `estadoAnterior` y `estadoNuevo`, o de `valorAnterior` y `valorNuevo`. `responsableId` es el `X-Usuario-Id` que el gateway entrega al servicio. `evaluacion.puntaje-cambiado` se agregó después del diseño inicial porque `evaluacion.terminada` solo lleva el total y no permite reconstruir qué cambió.

## 8. Resiliencia (en el gateway)

| Mecanismo | Valor |
|---|---|
| Plazo por solicitud | 3 s en total, reintentos incluidos (es el máximo de RNF-07). Cada intento usa el tiempo que queda del plazo |
| Plazo interno de cada servicio | menor que el del gateway: cada servicio usa un plazo propio hacia sus dependencias para que su 503 llegue antes de que el gateway corte a los 3 s. `convocatorias` espera 2 s la conexión con RabbitMQ (`convocatorias.espera-conexion-ms`) |
| Llamadas de `ia` | mismo plazo de 3 s, sin excepción. El cliente de `ia` hacia su proveedor usa un plazo propio menor que 3 s. El proveedor previsto es Groq (`llama-3.1-8b-instant`) con `max_tokens=120`, y su ficha indica unos 560 tokens por segundo, es decir, una estimación de 0,2 s de generación más la red, que se comprueba con la prueba de RNF-07 al construir `ia`. Si el proveedor no responde a tiempo, 503 `servicio-no-disponible` y la descripción se escribe a mano (RF-13) |
| Reintentos | solo en `GET`, hasta 2 más, con 200 ms de espera, dentro del plazo de 3 s. Nunca en `POST` |
| Circuit breaker | por servicio destino. Abre tras 5 fallos en 30 s. Cuenta timeouts, errores de conexión y respuestas 5xx; los 4xx no cuentan. Con el circuito abierto responde 503 de inmediato. Tras 15 s deja pasar una solicitud de prueba |
| Límite de solicitudes | 60 por minuto por IP; 10 por minuto en `/api/v1/auth/login` |
| Qué ve el usuario | 503 con `servicio-no-disponible` y la cabecera `Retry-After`. Nunca un error genérico ni una operación dada por buena |

## 9. Orden de arranque (para el compose)

| Servicio | Espera a que estén saludables |
|---|---|
| `db-identidad`, `db-convocatorias`, `rabbitmq` | nada |
| `rabbitmq-init` | `rabbitmq` |
| identidad | `db-identidad` |
| convocatorias | `db-convocatorias`, `rabbitmq-init` (terminado con éxito) |
| notificaciones | `rabbitmq-init` (terminado con éxito) |
| gateway | `identidad`, `convocatorias`, `notificaciones` |

`rabbitmq-init` se ejecuta una vez y termina con código 0; si la importación falla, termina con error y el compose no levanta los servicios que dependen de él. Importar dos veces las mismas definiciones no rompe nada.

Cada servicio se puede correr solo (`docker build` o `mvn spring-boot:run`) mientras el compose integrado no esté listo.

## 10. Estado de implementación y OpenAPI

- El `api/openapi.yaml` describe el diseño completo, pero cada operación lleva `x-estado: implementado` o `x-estado: planeado`. Las planeadas empiezan su descripción con "No implementado en la prueba de concepto de E2" y documentan el 503 `servicio-no-disponible`, que es lo que responde hoy el gateway.
- Las operaciones implementadas son exactamente las de la sección 5. Deben responder tal como las describe el OpenAPI: los ejemplos del contrato salen de respuestas reales.
- Los endpoints representativos del documento (login, publicar, `GET /convocatorias/{id}`) son operaciones implementadas.
- Servidor único en el OpenAPI: el gateway, `http://localhost:8000`. Los puertos internos no aparecen.

## 11. Convención técnica de los servicios (Java)

Todos los servicios usan el mismo stack. Los nombres de variables de la sección 2 no cambian.

| Aspecto | Valor |
|---|---|
| Lenguaje | Java 25 (LTS) |
| Framework | Spring Boot 4.1.x, con la última 4.1 disponible al crear el proyecto |
| Build | Maven, un `pom.xml` por servicio |
| Base de datos | PostgreSQL 16 y driver `postgresql` |
| Spring Cloud | solo si el servicio lo usa: versión 2025.1.4. La 2025.0.x no funciona con Boot 4.0.1 o posterior |
| JWT | `jjwt`, como en CHRSweb (0.11.5). Si no funciona con Boot 4, se avisa al grupo antes de cambiarla |
| Pruebas | JUnit con `spring-boot-starter-test` |

**Estructura de cada servicio:** `src/<servicio>/` con `pom.xml`, `Dockerfile`, `src/main/java`, `src/main/resources` y `src/test/java`.

**Configuración:** `application.properties` lee las variables de la sección 2 y no lleva valores fijos.

| Propiedad | Valor |
|---|---|
| `server.port` | `${PORT}` |
| `spring.datasource.url` | `jdbc:postgresql://${DB_HOST}:${DB_PORT}/${DB_NAME}` |
| `spring.datasource.username` / `password` | `${DB_USER}` / `${DB_PASSWORD}` |
| `spring.rabbitmq.host` / `port` / `username` / `password` | `${RABBITMQ_HOST}` / `${RABBITMQ_PORT}` / `${RABBITMQ_USER}` / `${RABBITMQ_PASSWORD}` |

**Esquema de la base:** con Flyway (migraciones en `src/main/resources/db/migration`) y `spring.jpa.hibernate.ddl-auto=validate`. No se usa `ddl-auto=update`: es la causa del riesgo R4 en CHRSweb.

**Dockerfile:** dos etapas. Se compila con una imagen de Maven con JDK 25 y se ejecuta con `eclipse-temurin:25-jre-alpine`, con un usuario sin privilegios.

**Errores:** formato de la sección 6, con `ProblemDetail` y `type` igual al catálogo.
