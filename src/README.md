# src

Código de los servicios del SSDC distribuido. Cada carpeta tiene su propio Dockerfile (construcción en varias etapas) y se levanta con el `docker-compose.yml` de la raíz.

| Carpeta | Servicio | Puerto interno |
|---|---|---|
| `gateway` | API Gateway (único puerto publicado: 8000) | 8000 |
| `identidad` | Login y tokens JWT | 8001 |
| `convocatorias` | Convocatorias y eventos | 8002 |
| `notificaciones` | Consumidor de eventos y lista de avisos | 8003 |
| `plantilla-java` | Plantilla base para los servicios nuevos | no se levanta |

Las instrucciones para levantar el sistema, probarlo y detenerlo están en el [README de la raíz](../README.md).
