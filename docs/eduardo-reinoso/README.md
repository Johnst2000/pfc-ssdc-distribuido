# GA-TL-03: carpeta de Eduardo Reinoso Vélez

**Contrato OpenAPI 3 del servicio de postulaciones del SSDC**

Actividad individual GA-TL-03 (Aplicaciones Distribuidas, ISR-701, séptimo nivel, paralelo A). Esta es la carpeta del integrante, como indicó el docente: cada integrante trabaja en la suya.

## Historial anterior a esta carpeta

El trabajo empezó en un repositorio individual, para no ensuciar este repositorio mientras el equipo cerraba la entrega E2: https://github.com/ereinosov/app-dist-ga-tl-03-openapi

Ese repositorio conserva los commits del 1 al 4 de diciembre de 2026 (hasta `05f17ac`): la estructura inicial, el contrato, los ajustes tras la validación, la captura de Swagger Editor, la colección de Postman y el documento LaTeX. Los commits de esta carpeta en el PFC son la copia final de ese trabajo.

## Contenido
```
api/openapi.yaml                           contrato OpenAPI 3.0.3 del servicio postulaciones
api/postulaciones.postman_collection.json  colección de Postman (5 endpoints, con ejemplos)
api/postulaciones.postman_environment.json entorno de Postman (baseUrl y token)
capturas/                                  validación en Swagger Editor y colección importada en Postman
ga-tl-03.tex, ga-tl-03.pdf                 documento LaTeX y su PDF compilado
```

## Colección de Postman
1. En Postman, importar `api/postulaciones.postman_collection.json` y `api/postulaciones.postman_environment.json`.
2. Seleccionar el entorno «GA-TL-03 - local», que define `baseUrl` (`http://localhost:8083`) y `token`.
3. Para probar contra un servicio en ejecución, pegar un JWT válido en `token`. Los ejemplos de respuesta guardados en cada request son los de `api/openapi.yaml`.

Esta colección es independiente de `docs/api/ssdc-postulaciones.postman_collection.json`, que es del equipo y apunta al gateway.

## Compilación del documento
- Compilador: `pdflatex` (TeX Live o MiKTeX).
- Archivo principal: `ga-tl-03.tex`.
- Comandos, desde esta carpeta (`docs/eduardo-reinoso/`): `pdflatex ga-tl-03.tex` y, después, `pdflatex ga-tl-03.tex` otra vez (la segunda pasada actualiza las referencias internas). El documento no usa bibliografía, así que no se ejecuta `biber`.
- Dependencias: `babel` (con el idioma español), `lmodern`, `microtype`, `geometry`, `array`, `booktabs`, `url`, `hyperref` y `titlesec`.
- Resultado: `ga-tl-03.pdf`, de 2 páginas.
