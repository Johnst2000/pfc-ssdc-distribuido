# GA-TL-03: carpeta de John Silva

**Contrato OpenAPI 3 del servicio de postulaciones del SSDC** (actividad individual, Aplicaciones Distribuidas ISR-701, 7.º A, equipo CHRS).

## Contenido
```
api/openapi.yaml                           contrato OpenAPI 3.0.3 (5 operaciones bajo /api/v1/postulaciones)
api/postulaciones.postman_collection.json  colección de Postman, con ejemplos de solicitud y de respuesta
api/postulaciones.postman_environment.json entorno de Postman (baseUrl y token)
tools/generar_postman.py                   genera la colección a partir del contrato
capturas/                                  validación en Swagger Editor y colección en Postman
ga-tl-03.tex, ga-tl-03.pdf                 documento LaTeX (2 páginas) y su PDF
```

## Ver el contrato
1. En [Swagger Editor](https://editor.swagger.io/): **File → Import file** y elegir `api/openapi.yaml`.

## Usar la colección de Postman
1. En Postman, **Import** y elegir `api/postulaciones.postman_collection.json` y `api/postulaciones.postman_environment.json`.
2. Elegir el entorno «GA-TL-03 - local (John Silva)». `baseUrl` es `http://localhost:8000` (gateway) y `token` está vacío.
3. Para probar contra un servicio real hay que pegar un JWT en `token`. El servicio `postulaciones` es de E3, así que hoy los ejemplos guardados de cada solicitud son los de respuesta del contrato.

Si se cambia el contrato, la colección se vuelve a generar con `python tools/generar_postman.py` (necesita `pyyaml`).

## Compilar el documento
- Compilador: `pdflatex`.
- Archivo principal: `ga-tl-03.tex`.
- Comandos, desde esta carpeta: `pdflatex ga-tl-03.tex` y otra vez `pdflatex ga-tl-03.tex`. No usa bibliografía.
- Dependencias: `babel` (español), `lmodern`, `microtype`, `geometry`, `array`, `booktabs`, `url`, `hyperref`, `titlesec`.
