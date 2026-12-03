# Plantilla de servicio Java

Base común de los servicios de E2 (contrato, sección 11). Trae solo lo que todos repiten: `pom.xml` con Java 25 y Spring Boot 4.1.3, `Dockerfile` de dos etapas con healthcheck, `application.properties` con `server.port=${PORT}` y `GET /health`.

## Cómo usarla

1. Copiar la carpeta a `src/<servicio>/` (por ejemplo `src/identidad/`).
2. Cambiar `artifactId` en el `pom.xml`, `spring.application.name` en `application.properties` y el paquete `ec.uteq.ssdc.plantilla` por `ec.uteq.ssdc.<servicio>`.
3. Agregar al `pom.xml` solo lo que el servicio use (base de datos, RabbitMQ, JWT).
4. Apuntar el `build:` del compose a `./src/<servicio>`.

No contiene errores RFC 9457, base de datos ni RabbitMQ: cada servicio los agrega según el contrato.

## Probarla sola (Docker Desktop abierto, desde esta carpeta)

```
docker build -t plantilla .
docker run --rm -e PORT=8000 -p 8000:8000 plantilla
```

En otra terminal: `curl.exe http://localhost:8000/health` debe responder `{"servicio":"plantilla","estado":"ok"}`.
