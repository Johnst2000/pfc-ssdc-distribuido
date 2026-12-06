# Bitácora del equipo CHRS

Registro de las sesiones de trabajo del equipo (fecha, integrantes presentes, decisiones tomadas y problemas resueltos).

---

## 18 de noviembre de 2026 — Planificación inicial de TA-PFC-E1

**Registrado por:** John Silva Triviño
**Presentes:** John Silva Triviño

**Decisiones**

- Se parte del SSDC (proyecto de Aplicaciones Web) como línea base y se evoluciona a una arquitectura distribuida.
- Se crea este repositorio público nuevo; no se usa CHRSweb como repositorio de entrega.
- Roles propuestos: Líder de Desarrollo (John), Responsable de Documentación (Aldair), Arquitecto (Eduardo) y Responsable de Calidad (Joseph). Quedan pendientes de confirmación del grupo.
- FORM-TL-02 y FORM-IC-01 no se consideran requisito, según la respuesta del docente en el grupo de WhatsApp.
- Para los riesgos de FORM-AC-01, cada integrante usará el incidente que analizó en su equipo, citando el informe oficial de su caso.

## 18 de noviembre de 2026 — Plantilla de ADR

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se agrega `docs/adr/PLANTILLA-ADR.md` con los cuatro apartados que pide la tarea (contexto, opciones, decisión y consecuencias), para usarla en el ADR-001 y el ADR-002.

## 19 de noviembre de 2026 — Fila de riesgo R4

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se agrega `docs/secciones/12_riesgo_R4.tex` con la fila R4 del análisis de riesgos, basada en el incidente de Amazon S3 (28 de febrero de 2017).
- Se comprobó en el repositorio CHRSweb que `spring.jpa.hibernate.ddl-auto=update` está activo (línea 56 de `application.properties`).
- Uso de IA: Claude (Sonnet 5.5) para verificar el dato en el código y el informe de AWS.

## 19 de noviembre de 2026 — Criterios de calidad

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Agregué `docs/secciones/06_requisitos_rnf.tex` con cuatro requisitos de calidad propuestos y sus criterios de aceptación y verificación.
- Dejé indicados los puntos que deben confirmarse después de la entrevista y cuando se defina la arquitectura.

**Commit:** `e93b938` — Define criterios de calidad del SSDC

## 19 de noviembre de 2026 — Entrevistas para el levantamiento de requisitos

**Registrado por:** Aldair Herrera Barco
**Presentes:** Ponce Ordoñez Jessica (Coordinadora de la carrera), Chiriboga Casanova Washington (Decano), Calderón Saltos Joseph, Herrera Barco Humberto, Reinoso Vélez Eduardo y Silva Triviño John.

**Trabajo realizado**

- Entrevista a Chiriboga Casanova Washington, Decano de la carrera. Medio: presencial.
- Entrevista a Ponce Ordoñez Jessica, Coordinadora de la carrera, grabada en dos partes.
- Los audios están en `/evidencias/`.

**Pendiente**

- Resumen de cifras y tabla de trazabilidad requisito → entrevista.

## 20 de noviembre de 2026 — Estado preliminar de requisitos de calidad

**Registrado por:** Joseph Calderón Saltos  
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se amplió `docs/secciones/06_requisitos_rnf.tex` con el estado preliminar de RNF-01 a RNF-04, tomando como referencia el comportamiento y las limitaciones descritos en `docs/secciones/09_comunicacion.tex`.
- Se indicaron las comprobaciones pendientes. No se realizaron pruebas nuevas.

**Commit:** `b2ec0a2` — Añadido estado preliminar de requisitos de calidad

## 20 de noviembre de 2026 — Bosquejo, diagramas C4, ADR y justificación

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se agrega `evidencias/bosquejo-arquitectura-1-2026-11-20.jpg`, el primer bosquejo a mano de la arquitectura (commit `6762d58`). Lo dibujó Eduardo a partir de una propuesta inicial de estructura redactada con ayuda de Claude. Es una propuesta individual, para discutir con el equipo.
- Se agregan los diagramas C4 de contenedores (`6ce954d`) y de contexto (`1500c83`), en `.drawio` y PNG. El de contenedores es la versión limpia del bosquejo: los servicios que guardan datos tienen su propia base PostgreSQL, la comunicación entre `convocatorias` y `notificaciones` es HTTP como en el esqueleto, y la cola de mensajes queda como componente planeado, pendiente del ADR-002.
- Se agregan el ADR-001 y la sección 07 (`a0a01d4`), y el ADR-002 con las secciones 08 y 11 (`74ecef5`). No incluyen mediciones ni cifras de la entrevista, que no estaban en el repositorio.
- Uso de IA: Claude (Sonnet 5.5) propuso la estructura inicial, redactó los borradores de los ADR y de las secciones 07, 08 y 11, y generó los archivos `.drawio` de los diagramas. Eduardo dibujó el bosquejo a mano, y revisó y ajustó los borradores.

## 21 de noviembre de 2026 — Actualización de calidad y riesgos

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se actualizaron los RNF-01 a RNF-06 y su trazabilidad con las entrevistas y con ISO/IEC 25010.
- Se amplió la sección de trabajos relacionados con un cuarto estudio sobre selección docente y su referencia.
- Se documentó el análisis CAP/PACELC para datos críticos del SSDC.
- Se incorporó el riesgo R1 en un archivo propio y se conservó el archivo de R4.

**Commits:** `418437c`, `33b7008`, `ef81eca`, `895ef42`, `720a04f`, `239842a`, `7333b29`, `7d9299f`, `1d1ba4c`, `2a9fbd6`, `c516cc6`, `11daa69`, `a222aa6`, `d47cf90`.

## 21 de noviembre de 2026 — Revisión de los ADR y video

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- El ADR-001 fue revisado por el equipo CHRS y el ADR-002 por John Silva Triviño. Ambos pasan de estado «propuesto» a «aceptado» y se actualiza el campo «Revisado por».
- Eduardo grabó su parte del video (diagramas C4 y ADR), a la espera de unirla con las partes de los demás integrantes en un único video.
- Sesión de diseño del equipo por llamada: estuvimos los cuatro integrantes (Joseph Calderón Saltos, Aldair Herrera Barco, Eduardo Reinoso Vélez y John Silva Triviño). Revisamos juntos el bosquejo de la arquitectura y el diagrama C4 de contenedores. Capturas: `evidencias/sesion-diseno-1-bosquejo-2026-11-21.jpeg` y `evidencias/sesion-diseno-2-c4-nivel2-2026-11-21.jpeg`.

## 21 de noviembre de 2026 — Cierre de aportes de calidad

**Registrado por:** Joseph Calderón Saltos  
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se ampliaron los trabajos relacionados y las referencias bibliográficas.
- Se completó mi análisis CAP/PACELC y se agregaron los riesgos R2 (Meta) y R3 (Fastly) en archivos separados.
- Se registraron mis entregables con sus issues y commits en `docs/secciones/14_aportes_ia.tex`.
- Grabé mi parte del video sobre los requisitos de calidad y el análisis CAP/PACELC.

**Commits:** `5a0e6d75`, `9bda3b80`, `a67e73fd`, `62f0f4bc`.

## 21 de noviembre de 2026 — Integración del documento

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Redacté la sección 02 (contexto) a partir de las entrevistas y compilé el primer PDF.
- Agregué las secciones 01 (resumen), 03 (objetivos) y 05 (requisitos funcionales con trazabilidad a las entrevistas).
- Integré en `main.tex` las secciones 01 a 05, 10, 14 y los riesgos R1 a R5.
- Agregué mi subsección de aportes y uso de IA en la sección 14.
- Grabé mi parte del video.

**Problemas resueltos**

- Conflictos al hacer `pull` por cambios simultáneos en `main.tex` y en la sección 14; se resolvieron con `git stash` y `pull --rebase`.

## 21 de noviembre de 2026 — Esqueleto, comunicación entre servicios y riesgo R5

**Registrado por:** John Silva Triviño
**Presentes:** John Silva Triviño

**Trabajo realizado**

- El 19 de noviembre agregué el esqueleto de dos servicios (convocatorias y notificaciones) con sus Dockerfile y el docker-compose, y documenté cómo ejecutarlo en `src/README.md`.
- El 20 de noviembre ejecuté el esqueleto con `docker compose up` y tomé las tres capturas de `evidencias/` (servicios en marcha, comunicación entre servicios y tolerancia a fallos). Escribí la sección 09 con el modelo de comunicación.
- Hoy redacté el riesgo R5 (error de automatización en Google Cloud 2019) y lo incluí en `main.tex`.
- Completé la sección 09 con una fila por cada interacción del diagrama C4 de contenedores.
- Agregué mi tabla de aportes y mi declaración de uso de IA en la sección 14.
- Grabé mi parte del video: el esqueleto funcionando y el porqué de HTTP síncrono con tiempo máximo de dos segundos.

**Problemas resueltos**

- Al actualizar el README pisé por error los cambios de Aldair; lo detecté al revisar el historial y restauré su versión.

**Commits:** `e842650`, `a1bd7a8`, `b62e503`, `4c9863b`, `9f61a3f`, `4143379`, `b9d7bcc`.

---

# TA-PFC-E2 (30 de noviembre al 5 de diciembre de 2026)

## 1 de diciembre de 2026 — Contrato de integración y borrador de OpenAPI

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se agrega `docs/contrato-integracion.md` (`9bbe409`): puertos, variables de entorno, JWT, rutas del gateway con roles, endpoints de la prueba de concepto, errores RFC 9457, evento de RabbitMQ y orden de arranque.
- Se reparte el trabajo de E2 entre los cuatro integrantes, con las dependencias entre partes.
- Se agrega `api/openapi.yaml` (`5ea3950`) como borrador con los 7 endpoints de la prueba de concepto. Faltan `postulaciones` y los ejemplos reales.
- Se revisan los commits de John del día. Se corrigen los nombres de `.env.example` según el contrato (`fecaf76`) y se agrega `.gitattributes` (`40ba8d9`).
- Uso de IA: Asistencia de Claude (Sonnet 5.5) para dar formato al archivo del contrato, maquetar el esqueleto de openapi.yaml y facilitar la consulta técnica de RabbitMQ.

**Decisiones**

- Los servicios van en Python 3.12 con FastAPI. Se consultó con los demás integrantes, principalmente con John.
- La topología de RabbitMQ la carga un contenedor `rabbitmq-init` por la API del broker, no `definitions.json` al arrancar: un nodo en blanco que importa definiciones no crea el usuario por defecto, y ponerlo en el archivo dejaría un secreto en el repositorio. Propuesta de John; el contrato se actualiza en `e8624a9`.

**Commits:** `9bbe409`, `e8624a9`, `5ea3950`.

## 2 de diciembre de 2026 — Postulaciones en el OpenAPI, ADR-003 y coherencia de los RNF

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se agregan al `api/openapi.yaml` las cinco operaciones de `postulaciones` como planeadas, adaptadas de la actividad individual GA-TL-03 al contrato del grupo (rutas por el gateway, `page`/`size`, errores RFC 9457, fechas en UTC). El contrato suma dos tipos de error planeados: `postulacion-duplicada` y `transicion-invalida`.
- Se revisa el avance del equipo en el repositorio. Se piden dos ajustes: mover el gateway a `src/gateway` y publicar el puerto 15672 de RabbitMQ solo en localhost.
- Se contrastan con el repositorio las cifras de CHRSweb que usan el ADR-001 y la sección 07: 324 archivos Java, 52 `*Controller.java` y `ddl-auto=update` en la línea 56 coinciden con `aldhair00/CHRSweb`, commit `86a238b`.
- Se detecta que ADR-001, ADR-002 y las secciones 07, 09 y 11 citaban RNF-04 como manejo de fallos, pero desde la actualización de la sección 06 del 21 de noviembre RNF-04 es auditoría. Se agrega RNF-07 (tolerancia a fallos) y se corrigen las citas.
- Se agrega `docs/adr/ADR-003.md` (descomposición en servicios y datos por servicio), en estado propuesto.
- Se compila `main.tex` (33 páginas, sin errores ni referencias sin resolver) y se ajusta el ancho de las columnas de las tres tablas de la sección 06, que se salían del margen.
- Uso de IA: Claude (Sonnet 5.5) como apoyo para verificar sintaxis YAML de `postulaciones` en el OpenAPI, contrastar el conteo de archivos de CHRSweb y revisar redacción y formato del ADR-003.

**Decisiones**

- RNF-07 restituye el requisito de manejo de fallos con la meta de 503 en un máximo de 3 s, tomada del contrato.
- En el ADR-003 se descartan una base compartida, identidad dentro del gateway y auditoría como librería de cada servicio.

**Commits:** `fe03462`, `8853d7a`, `4842c3d`.

## 1 de diciembre de 2026 — Versión mínima de identidad

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Se agrega `src/identidad` en su versión mínima: FastAPI con `GET /health` en el puerto 8001 y Dockerfile multi-stage con usuario sin privilegios, para que John pueda sumarlo al compose.
- Se probó localmente con `docker build` y `docker run`: `/health` responde `{"servicio": "identidad", "estado": "ok"}` y el healthcheck del contenedor pasa.
- Uso de IA: Claude (Opus 5.5) como apoyo puntual para redactar borradores iniciales del servicio base y del Dockerfile siguiendo el contrato de integración.

**Commits:** `df3cf88`.

## 2 de diciembre de 2026 — Identidad completa: login, refresh y clave pública

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Se revisa el ADR-003 contra `identidad`: coincide en datos propios (usuarios y refresh tokens en `db-identidad`) y en que la clave privada vive solo en el volumen `identidad-claves`. Se envían a Eduardo dos observaciones menores.
- Se completa `identidad` según las secciones 3 y 5 del contrato: tablas `usuarios` y `refresh_tokens`, contraseñas con bcrypt, JWT RS256 con `iss`, `sub`, `rol`, `iat`, `exp` y `jti`, acceso de 15 minutos y refresh de 7 días guardado solo en hash y con rotación.
- Endpoints: `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh` y `GET /api/v1/auth/public-key`. Errores en formato RFC 9457 (`credenciales-invalidas`, `refresh-invalido` y `validacion` con la lista de campos).
- El par de claves RSA se genera al primer arranque en `/claves` y el usuario inicial se crea desde `ADMIN_USUARIO` y `ADMIN_CLAVE`. Ningún secreto en el código.
- Se probó contra PostgreSQL 16: login correcto e incorrecto, verificación del token con la clave pública, refresh, rechazo del refresh ya usado, error 422 y reinicio sin duplicar el administrador ni regenerar las claves.
- Uso de IA: Claude (Opus 5.5) como apoyo en la redacción de algunos fragmentos del código y casos de prueba, con revisión y ajuste manual posterior.

**Decisiones**

- El refresh se guarda con SHA-256 y no con bcrypt: es un valor largo y aleatorio, y bcrypt solo considera los primeros 72 bytes.
- El servicio no arranca si faltan sus variables de entorno, para no tener valores secretos por defecto.

**Commits:** `34a5f04`, `aeb5432`, `a850995`.

## 3 de diciembre de 2026 — Cambio a Java, plantilla de servicio y ADR-004

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Los servicios pasan a Java 25, Spring Boot 4.1.3, Maven y PostgreSQL 16, decisión que el equipo ya había acordado. Se comprueba en local que la imagen `eclipse-temurin:25-jre-alpine` trae `wget` (BusyBox) y no `curl`, que la dependencia de RabbitMQ para Spring Boot 4.1.3 se resuelve y que `jjwt` 0.11.5, el de CHRSweb, firma y verifica RS256 con Spring Boot 4.1.3 y Java 25.
- Se agrega `src/plantilla-java/` (pom, Dockerfile en dos etapas, `GET /health` y README). Se probó con `docker build` y `docker run`: `/health` responde `{"servicio":"plantilla","estado":"ok"}`.
- El contrato adopta el stack Java: healthcheck con `wget`, errores de validación 422 con `ProblemDetail` y una sección 11 con la convención de los servicios. El ADR-003 y su resumen en la sección 11 del informe se actualizan al mismo stack.
- Las secciones 08 y 09 se reescriben con el gateway, siete servicios, RabbitMQ y cinco bases, y con el flujo de E2. El C4 nivel 2 suma `identidad` y su base, cambia las etiquetas a Java y agrega la consulta de `postulaciones` a `convocatorias`.
- Se agrega `docs/adr/ADR-004.md` (resiliencia en el gateway y entrega de eventos) y su resumen en la sección 11. Al redactarlo se aclara en el contrato y en la sección 09 que los 3 s son el plazo total de la solicitud, con los reintentos incluidos, porque con 3 s por intento el 503 podía tardar unos 9 s y RNF-07 pide 3 s como máximo.
- Se avisa al grupo del cambio a Java y de los archivos que deben leer.
- Uso de IA: Claude (Sonnet 5.5) para contrastar compatibilidad de dependencias en Spring Boot 4.1.3 y apoyar en la maquetación LaTeX de las secciones 08, 09, 11 y los ADR-003 y ADR-004 sobre las decisiones ya definidas. Verificado mediante pruebas locales con Docker y compilación del informe.

**Decisiones**

- Se mantiene Spring Boot 4.1.3, la versión con la que se hicieron las comprobaciones de la plantilla. La 4.2.0 se publicó el 19 de noviembre.
- Plazo de 3 s por solicitud en el gateway, con los reintentos de `GET` dentro del plazo (ADR-004).

**Commits:** `f370959`, `07d25c9`, `054bbe5`, `2e82ba4`, `a254abf`, `6956b53`.

## 3 de diciembre de 2026 — Identidad en Java (Spring Boot)

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Por el cambio de stack a Java (sección 11 del contrato), se porta `identidad` desde Python a Spring Boot 4.1.3 con Java 25 y Maven, a partir de `src/plantilla-java/`. Se elimina la versión en Python en el mismo commit.
- Esquema con Flyway (`V1__crear_usuarios_y_refresh_tokens.sql`) y `ddl-auto=validate`; entidades JPA para `usuarios` y `refresh_tokens`.
- Contraseñas con BCrypt (`spring-security-crypto`) y JWT RS256 con `jjwt` 0.11.5, como en CHRSweb. Se mantienen los claims, la vida de los tokens y la rotación del refresh de la versión anterior.
- Errores con `ProblemDetail` y los tipos del catálogo de la sección 6 (`credenciales-invalidas`, `refresh-invalido`, `validacion`).
- Se agregan tres pruebas JUnit: claims del token de acceso verificados con la clave pública, rechazo del token de acceso usado como refresh y conservación de las claves al reiniciar.
- Se probó con Docker contra PostgreSQL 16: Flyway creó las tablas, Hibernate las validó y el login devolvió el par de tokens con `expiresIn` de 900.
- Uso de IA: Claude (Opus 5.5) para portar el código de Python a Java; la prueba con Docker la hice en mi máquina.

**Problemas resueltos**

- Un `git pull` con cambios de otros integrantes generó un commit de merge; se confirmó sin conflictos.

**Commits:** `18b69af`, `f10992c`, `2f8d62e`.

## 1 de diciembre de 2026 - Primera versión del gateway

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se crea la primera versión del gateway en FastAPI con `GET /health`, dependencias y Dockerfile.
- Se agregan las pruebas iniciales del endpoint de salud.

**Commits:** `b07e3d0` (Crea gateway FastAPI mínimo con healthcheck), `b2e91d7` (Agrega pruebas iniciales del gateway).

## 2 de diciembre de 2026 - Gateway FastAPI: estructura, Docker y errores comunes

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se organiza el gateway en `src/gateway`, se fijan sus dependencias y se adapta el Dockerfile al contexto de construcción del servicio.
- Se unifica la respuesta de errores HTTP en `application/problem+json`, conforme al contrato de integración y al catálogo RFC 9457.
- Estos cambios corresponden a la implementación inicial en Python; posteriormente el equipo acordó migrar los servicios de E2 a Java con Spring Boot.

**Commits:** `2e9d196` (Mueve gateway a src y fija dependencias), `fede229` (Adapta Dockerfile del gateway al contexto src), `0009630` (Unifica errores HTTP del gateway en problem json).

## 3 de diciembre de 2026 - Finalización de GA-TL-03 y migración del gateway para TA-PFC-E2

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se agrega la colección de Postman para las cinco operaciones planeadas del servicio de Postulaciones y el entorno local correspondiente.
- Los ejemplos representan las operaciones planeadas para E3.
- Se finaliza la actividad GA-TL-03 de diseño y documentación del API REST con OpenAPI 3 para Postulaciones, incluyendo la revisión de sus cinco operaciones, los ejemplos de Postman, el informe y la evidencia de validación solicitada.
- Se revisa la consigna de TA-PFC-E2 y el cambio acordado al stack Java 25, Spring Boot 4.1.3, Maven y PostgreSQL 16; se leen el contrato de integración y los ADR-003 y ADR-004.
- Se migra el gateway desde Python a Java usando la plantilla del equipo. Se incorporan verificación de JWT RS256, enrutamiento con roles, límite de solicitudes, plazo total de 3 s, reintentos solo para GET, circuit breaker y errores 503 en `application/problem+json` con `Retry-After`.
- Se agregan pruebas JUnit para el enrutamiento, el formato RFC 9457 y un contrato HTTP que comprueba 503 en `application/problem+json`, `Retry-After` y menos de 3 s cuando identidad no responde. Quedan pendientes de ejecución porque el entorno no tiene Java/Maven y Docker no pudo acceder a su archivo de bloqueo.
- En la revisión de calidad del informe se actualiza el análisis CAP/PACELC para la arquitectura de E2 y se ponen al día los riesgos R1, R2 y R3, distinguiendo el diseño acordado de las pruebas todavía pendientes.
- Se ajusta la carga de la clave pública: el gateway continúa reintentando cada 2 s si identidad tarda más de 60 s, y mantiene las rutas protegidas en 503 hasta obtenerla.
- Se identifican pendientes de integración grupal: el archivo principal y el PDF siguen rotulados como E1; la bibliografía tiene 10 referencias frente al mínimo de 12; y aún falta comprobar en la copia integrada el C4 nivel 3, ADR-005, el compose completo y sus evidencias de ejecución. También se debe confirmar que ADR-003/004 reflejen la última revisión compartida.

**Commits:** `bacefce` (Agrega colección de Postman para Postulaciones), `d4af092` (Migra el gateway a Java e incorpora resiliencia).

## 2 de diciembre de 2026 — RabbitMQ y compose de la E2

**Registrado por:** John Silva Triviño
**Presentes:** John Silva Triviño

**Trabajo realizado**

- El 1 de diciembre moví el docker-compose a la raíz, corregí el README y el .gitignore, y agregué .env.example y .gitattributes (`fecaf76`, `40ba8d9`).
- Agregué `rabbitmq/definitions.json` con el exchange `ssdc.eventos`, la cola de notificaciones y la cola de fallidos (`e9142af`).
- Agregué al compose RabbitMQ, la base db-convocatorias y el contenedor `rabbitmq-init`, que carga las definiciones por la API del panel (`e5115ff`).
- Hoy publiqué el panel de RabbitMQ solo en 127.0.0.1:15672, como pidió Eduardo, y le agregué reintentos a `rabbitmq-init` (`b11a6ce`).
- Probé el compose en mi equipo con `docker compose up --build`. RabbitMQ y la base quedan healthy, `rabbitmq-init` termina con código 0 y el panel muestra las dos colas. Repetí `docker compose up` y volvió a terminar con 0. Capturas en `evidencias/04`, `05` y `06`.
- Uso de IA: Claude (Sonnet 5.5) me guió para que pueda prepara definitions.json, docker-compose y .env.example, y me corrigió en los comandos de Docker y Git. Yo adapté los nombres al contrato de Eduardo, probé el compose en mi equipo (healthchecks, código 0 de rabbitmq-init, colas en el panel, repetición del up) y corregí los errores que aparecieron.

**Problemas resueltos**

- `rabbitmq-init` falló con código 7 porque el healthcheck con ping marca healthy unos segundos antes de que el panel escuche. Se resolvió con `--retry 15 --retry-delay 2 --retry-connrefused` en curl.
- `git push` desde VS Code fallaba por una credencial de otra cuenta guardada en Windows. La quité y entré con mi cuenta.
- Había contenedores antiguos con el mismo nombre; los borré con `docker rm`.

**Commits:** `fecaf76`, `40ba8d9`, `e9142af`, `e5115ff`, `b11a6ce`.

## 3 y 4 de diciembre de 2026 — Servicios en Java dentro del compose

**Registrado por:** John Silva Triviño
**Presentes:** John Silva Triviño

**Trabajo realizado**

- Siguiendo el cambio acordado con Eduardo (Java 25, Spring Boot 4.1.3 y Maven), el 3 de diciembre agregué al compose `db-identidad`, `identidad` y `gateway`. Levanté todo con `docker compose up --build`: las dos bases, RabbitMQ, identidad y gateway quedaron healthy, `rabbitmq-init` terminó con código 0 y `GET /health` del gateway respondió `{"servicio":"gateway","estado":"ok"}`. Captura en `evidencias/07` (`76c61c9`).
- El 4 de diciembre migré `convocatorias` a Java a partir de la plantilla del equipo: `GET /api/v1/convocatorias` con paginación, `GET /api/v1/convocatorias/{id}` y `POST /api/v1/convocatorias/{id}/publicar`. La tabla se crea con una migración de Flyway y Hibernate solo valida el esquema. Al publicar, el servicio emite `ConvocatoriaPublicada` en `ssdc.eventos` con Spring AMQP, mensaje persistente y espera de la confirmación del broker. Borré la versión en Python en el mismo commit (`47cbc37`).
- Pruebas de convocatorias: 7 pruebas unitarias pasan con `mvn test`. En el compose probé el listado, la publicación (la cola mostró 1 mensaje), el 409 al publicar otra vez, y el 503 con RabbitMQ apagado: la convocatoria 2 siguió en `borrador`. Capturas en `evidencias/08`, `09` y `10`.
- Al probar por el gateway con RabbitMQ detenido, el cliente recibió `servicio-no-disponible` y no `broker-no-disponible`. Joseph corrigió el gateway (`22d0a21`); al repetir la prueba siguió igual porque `convocatorias` tardaba unos 4 s en rendirse (los registros mostraban `UnknownHostException: rabbitmq`) y el gateway corta a los 3 s. Agregué en `convocatorias` un plazo de 2 s para abrir la conexión, con una prueba unitaria (8 pruebas pasan). Con ambas correcciones el gateway devuelve 503 `broker-no-disponible` y la convocatoria sigue en `borrador`. Capturas en `evidencias/23`, `24`, `25` y `26`.
- Migré `notificaciones` a Java: consumidor de `notificaciones.convocatoria-publicada` con confirmación manual, tres intentos con 1 s de espera, `reject` sin reencolar hacia la cola de fallidos e ignorando un `eventId` repetido; `GET /api/v1/notificaciones` guarda en memoria. Borré la versión en Python y agregué a notificaciones al `depends_on` del gateway (`9f1d1a3`).
- Pruebas de notificaciones: 6 pruebas unitarias pasan. En el compose, publicar la convocatoria 2 dejó la notificación en la lista de la API y la cola en 0. Publiqué a mano en el panel `esto no es json`: en los logs aparecen los 3 intentos y el rechazo, y la cola de fallidos queda con 1 mensaje. Capturas en `evidencias/11` a `16`.
- Uso de IA: Claude (Sonnet 5.5) corrigío el código base de convocatorias y notificaciones y el compose a partir del contrato de integración, y me guió en los comandos. Yo formule el código, ejecuté las pruebas unitarias, levanté el compose en mi equipo, hice las pruebas de publicación, 409, 503 y cola de fallidos, y corregí los errores que aparecieron.

**Problemas resueltos**

- `docker compose up` falló por un contenedor antiguo llamado `ssdc-rabbitmq`; lo borré con `docker rm -f` por nombre.
- En PowerShell, `curl` es un alias de `Invoke-WebRequest` y pide confirmación; usé `curl.exe`.
- Como solo el gateway sale al host, las pruebas de convocatorias y notificaciones las hice con `docker exec ssdc-gateway wget` dentro de la red de Docker.
- Al sincronizar en VS Code, Git creó un commit de merge porque mis compañeros habían subido cambios; no hubo conflictos.

**Límite conocido:** si el commit de la base fallara justo después de publicar el evento, el evento ya habría salido. Un patrón outbox lo resolvería; queda como mejora.

**Commits:** `76c61c9`, `47cbc37`, `9f1d1a3`.

## 4 de diciembre de 2026 - Corrección de los 503 y del disyuntor del gateway

**Registrado por:** Joseph Calderón Saltos
**Presentes:** Joseph Calderón Saltos

**Trabajo realizado**

- Se corrigió el caso reportado por John. Cuando Convocatorias responde 503 `broker-no-disponible` al publicar, el gateway conserva ese error. Si el servicio no responde o el circuito está abierto, el gateway genera 503 `servicio-no-disponible` con `Retry-After`.
- Se ajustó el disyuntor para abrir al acumular cinco fallos por servicio en 30 segundos, incluso si hubo respuestas exitosas entre ellos. Después de 15 segundos se permite un intento de prueba.
- Se añadieron pruebas para el error de RabbitMQ y el disyuntor. Quedan por ejecutar las pruebas y repetir en Compose los dos casos de 503, medir el tiempo de respuesta y guardar las capturas.
- Se usó Codex para revisar el contrato y preparar los cambios y las pruebas.

**Commit:** `22d0a21` (Corrige los errores 503 y el disyuntor del gateway).

## 4 de diciembre de 2026 — C4 nivel 3, secciones 16, 18 y 25 y alineación del contrato

**Registrado por:** Eduardo Reinoso Vélez
**Presentes:** Eduardo Reinoso Vélez

**Trabajo realizado**

- Se dibuja a mano el bosquejo de la descomposición en servicios y se guarda en `evidencias/bosquejo-descomposicion-2026-12-04.jpg`. A partir de él se arma el C4 nivel 3 en tres hojas de draw.io (`docs/diagramas/c4-nivel3-componentes.drawio`) y se exportan tres PNG. La primera hoja usa las clases del código de E2; las otras dos son diseño de postulaciones, evaluación, auditoría e IA.
- La sección 08 suma el nivel 3 y se corrigen en ella la cifra de niveles, el nombre del evento `convocatoria.publicada` y las responsabilidades de `evaluacion`, `ia` y `postulaciones`.
- El contrato incorpora `evaluacion`, `auditoria` e `ia` y el evento de cambio de puntaje. La descripción de `GET /api/v1/auditoria/eventos` en el OpenAPI pasa a decir que `auditoria` guarda los cinco eventos del contrato, como la sección 08.
- Se agregan las secciones 16 (descomposición en servicios y bases de datos), 18 (contrato de la API) y 25 (resúmenes de ADR-003, ADR-004 y ADR-005, movidos desde la 11).
- Al abrir el OpenAPI en Swagger Editor aparece una advertencia por un `enum` con valor nulo en `EntradaHistorial.estadoAnterior`. Se quita el `enum` y se listan los valores en la descripción; la captura sin advertencias queda en `evidencias/27-openapi-validado-swagger-editor.png`.
- Se actualiza el README con la estructura real del repositorio.
- Uso de IA: Claude (Sonnet 5.5) empleado como apoyo para estructurar el formato XML del archivo `.drawio` a partir del bosquejo dibujado a mano, dar formato en LaTeX, pulir la redacción técnica de las secciones esquematizadas por el autor y verificar la consistencia de nomenclatura entre el contrato de integración, el OpenAPI y la sección 08. Eduardo validó personalmente cada cambio compilando el documento completo con `pdflatex` sin errores, verificando el conteo de rutas y operaciones (17 y 18) directamente sobre `api/openapi.yaml`, contrastando los nombres de clases, puertos y eventos contra `src/` y el contrato, y comprobando el esquema en Swagger Editor tras corregir la advertencia en `EntradaHistorial.estadoAnterior`.

**Decisiones**

- Los resúmenes de los ADR de E2 salen de la sección 11 y van a la 25, para que la 11 conserve solo los de la primera entrega.
- La ruta `GET /api/v1/auth/public-key` sigue fuera del OpenAPI, porque no es parte de la API que se expone al cliente.

**Commits:** `2d33921`, `214f90d`, `b9628a9`, `2665752`.

## 4 de diciembre de 2026 — Requisitos de E2 e integración del documento

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Se amplía RF-11 y se agregan RF-12 a RF-14 en una tabla aparte, con su fuente en CHRSweb (commit `86a238b`). RF-14 respalda `convocatorias` y `notificaciones`.
- Se corrige el cronograma: E2 en la semana 6.
- Se integran en `main.tex` las secciones de E2 con `\IfFileExists`, numeradas como su archivo; portada en versión 2.0; la sección 14 de E1 pasa a un anexo. Decisión acordada con Eduardo.
- Uso de IA: Claude (Opus 5.5) para corregit la redacción de los requisitos nuevos e integrar `main.tex`.

**Commits:** `59cf3a3`, `59dd3f3`, `bdf889f`, `58279db`.

## 5 de diciembre de 2026 — Matriz, seguridad, referencias y cierre del documento

**Registrado por:** Aldair Herrera Barco
**Presentes:** Aldair Herrera Barco

**Trabajo realizado**

- Se agrega la matriz de trazabilidad (sección 23): RF-01 a RF-14 y RNF-01 a RNF-07 con su servicio y su operación del OpenAPI o evento, y la comprobación inversa servicio → requisitos. RF-10 queda atendido en parte.
- Se agrega la sección 20 (seguridad entre servicios), basada en `identidad` y en la sección 17.
- Se agregan tres referencias de revista con DOI (2022, 2023 y 2025), verificadas en la página de cada editorial; el total sube a 13.
- Se eliminan los desbordes del documento (de 6 a 0) y se recompila `main.pdf`.
- Se prepara el PDF de una página para el SGA.
- Uso de IA: Claude (Opus 5.5) para la matriz, el borrador de la sección 20 y la corrección de los desbordes.

**Commits:** `3b94fb6`, `1cb5deb`, `c1dfc12`, `8bff866`.
