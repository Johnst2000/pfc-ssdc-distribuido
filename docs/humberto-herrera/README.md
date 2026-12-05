# GA-TL-03 — Contrato OpenAPI 3 del servicio de Postulaciones

**Carpeta de Humberto Aldair Herrera Barco** · Equipo CHRS
Aplicaciones Distribuidas (ISR-701) · UTEQ · SPA 2026–2027, 7.º semestre, paralelo A

Actividad individual GA-TL-03. Como indicó el docente, cada integrante trabaja en su propia carpeta dentro del repositorio del PFC.

## Historial anterior a esta carpeta

Empecé el trabajo en un repositorio individual: https://github.com/aldhair00/GA-TL-03

Ahí están los commits del 3 de diciembre de 2026: la base del contrato (información del API, servidor, esquema Bearer JWT y formato de error), los esquemas de datos y el README inicial. Desde el 4 de diciembre el trabajo continúa en esta carpeta: los endpoints, la validación, la colección de Postman y el informe.

## Contexto

Postulaciones es el servicio que atiende el proceso central del SSDC: el docente envía su hoja de vida a una convocatoria publicada, el sistema marca si cumple los requisitos mínimos y los evaluadores llevan la postulación por cada etapa hasta el informe final.

El cliente no llama al servicio directamente. Toda solicitud entra por el gateway (`http://localhost:8000`), que verifica el JWT emitido por Identidad y reenvía el usuario y su rol en las cabeceras `X-Usuario-Id` y `X-Usuario-Rol`.

## Operaciones

| Método | Ruta | Descripción | Rol | RF |
| --- | --- | --- | --- | --- |
| `POST` | `/api/v1/postulaciones` | Enviar una postulación con la hoja de vida en PDF | `POSTULANTE` | RF-01 |
| `GET` | `/api/v1/postulaciones` | Listar postulaciones con paginación | Autenticado | RF-02, RF-11 |
| `GET` | `/api/v1/postulaciones/{id}` | Consultar una postulación | Autenticado | RF-03 |
| `PUT` | `/api/v1/postulaciones/{id}/estado` | Cambiar la etapa de una postulación | `EVALUADOR` | RF-03, RF-04 |
| `GET` | `/api/v1/postulaciones/{id}/historial` | Ver los cambios de estado con su fecha | Autenticado | RF-03 |

Un usuario con rol `POSTULANTE` solo ve sus propias postulaciones.

## Convenciones del contrato

- **Autenticación:** Bearer JWT (RS256), con vigencia de 15 minutos.
- **Errores:** un solo formato, `application/problem+json` (RFC 9457).
- **Paginación:** `page` desde 1 y `size` entre 1 y 50 (10 por defecto).
- **Fechas:** ISO 8601 en UTC, con sufijo `Z`.

## Contenido

```text
docs/humberto-herrera/
├── README.md
├── api/
│   ├── openapi.yaml                             contrato OpenAPI 3.0.3
│   ├── postulaciones-herrera.postman_collection.json
│   └── ssdc-local-herrera.postman_environment.json
├── capturas/
│   └── validacion-swagger-editor.png            validación con fecha y hora
├── ga-tl-03-herrera.tex                         informe breve
└── ga-tl-03-herrera.pdf
```

## Cómo revisar el contrato

1. Abre [Swagger Editor](https://editor.swagger.io), selecciona *File → Import file* y carga `api/openapi.yaml`.
2. Comprueba que el panel de validación no muestre errores.
3. En Postman, importa la colección y el entorno de `api/` y completa `baseUrl` y `token`. No subas tokens reales.

## Estado

- [x] Información del API, servidor, esquema Bearer JWT y formato de error
- [x] Esquemas de datos
- [x] Endpoints
- [x] Validación en Swagger Editor
- [x] Colección de Postman
- [x] Informe en LaTeX

## Compilación del informe

- Compilador: `pdflatex` (TeX Live o MiKTeX). El informe no usa bibliografía, así que no hace falta `biber`.
- Paquetes: `inputenc`, `fontenc`, `babel` (español), `geometry`, `lmodern`, `microtype`, `array`, `booktabs`, `tabularx` y `hyperref`.
- Desde `docs/humberto-herrera/`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error ga-tl-03-herrera.tex
pdflatex -interaction=nonstopmode -halt-on-error ga-tl-03-herrera.tex
```

La segunda pasada actualiza las referencias internas. El resultado es `ga-tl-03-herrera.pdf`, de 2 páginas.