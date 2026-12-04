# GA-TL-03 — Contrato OpenAPI de Postulaciones

Calderón Saltos Joseph Alexander · Equipo CHRS · Aplicaciones Distribuidas (ISR-701), 7.º A.

- [Contrato OpenAPI 3.0.3](api/openapi.yaml) con las cinco operaciones de Postulaciones.
- [Colección de Postman](api/ssdc-postulaciones.postman_collection.json) y [entorno](api/ssdc-local.postman_environment.json).
- [Validación en Swagger Editor](capturas/01-swagger-validacion-fecha-hora.png), [vista de las cinco operaciones](capturas/02-swagger-cinco-endpoints.png), [ejemplo 201](capturas/03-swagger-respuesta-201.png) y [ejemplos de error](capturas/04-swagger-respuestas-de-error.png).
- [Fuente LaTeX del informe](GA-TL-03-Informe.tex).

## Consulta del contrato y los ejemplos

1. En [Swagger Editor](https://editor.swagger.io/), selecciona **File → Import file** y abre `api/openapi.yaml`.
2. En Postman, importa la colección y el entorno de `api/`. Selecciona el entorno **SSDC local**.
3. Abre una de las cinco solicitudes y selecciona uno de sus ejemplos guardados. El entorno define `baseUrl` en `http://localhost:8000` (gateway del PFC) y deja `token` vacío. Las operaciones de Postulaciones están previstas para E3. Los ejemplos guardados permiten consultar las respuestas definidas en el contrato.

## Compilación del informe

Ejecuta desde esta carpeta con una distribución LaTeX que tenga `babel` en español, `geometry`, `array`, `booktabs`, `tabularx` y `hyperref`.

```powershell
pdflatex -interaction=nonstopmode -halt-on-error GA-TL-03-Informe.tex
pdflatex -interaction=nonstopmode -halt-on-error GA-TL-03-Informe.tex
```

El aporte de Postman quedó registrado en el [commit bacefce](https://github.com/Johnst2000/pfc-ssdc-distribuido/commit/bacefce).
