"""Genera la coleccion y el entorno de Postman a partir de api/openapi.yaml,
para que los ejemplos de la coleccion sean los mismos del contrato."""
import json, uuid, yaml, sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
spec = yaml.safe_load((raiz / "api" / "openapi.yaml").read_text(encoding="utf-8"))

def resolver(nodo):
    if isinstance(nodo, dict) and "$ref" in nodo:
        cur = spec
        for parte in nodo["$ref"][2:].split("/"):
            cur = cur[parte]
        return resolver(cur)
    return nodo

ESTADOS = {200: "OK", 201: "Created", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden",
           404: "Not Found", 409: "Conflict", 422: "Unprocessable Entity",
           429: "Too Many Requests", 500: "Internal Server Error", 503: "Service Unavailable"}

def peticion(metodo, ruta, op, ejemplo_ruta):
    ruta_pm = ruta.replace("{id}", ejemplo_ruta)
    partes = [p for p in ruta_pm.strip("/").split("/")]
    url = {"raw": "{{baseUrl}}" + ruta_pm, "host": ["{{baseUrl}}"], "path": partes}
    params = [resolver(p) for p in op.get("parameters", [])]
    consulta = [p for p in params if p["in"] == "query"]
    if consulta and metodo == "GET" and "{id}" not in ruta:
        url["query"] = [{"key": p["name"], "value": str(p["example"]),
                         "disabled": p["name"] not in ("page", "size")} for p in consulta]
        url["raw"] += "?" + "&".join(f'{q["key"]}={q["value"]}' for q in url["query"] if not q["disabled"])
    elif consulta:
        url["query"] = [{"key": p["name"], "value": str(p["example"]), "disabled": True} for p in consulta]
    req = {"method": metodo, "header": [{"key": "Accept", "value": "application/json"}], "url": url}
    cuerpo = op.get("requestBody")
    if cuerpo:
        contenido = cuerpo["content"]
        if "multipart/form-data" in contenido:
            ej = contenido["multipart/form-data"]["example"]
            campos = []
            for k, v in ej.items():
                if k == "archivo":
                    campos.append({"key": k, "type": "file", "src": v})
                else:
                    campos.append({"key": k, "value": str(v), "type": "text"})
            req["body"] = {"mode": "formdata", "formdata": campos}
        else:
            ej = contenido["application/json"]["example"]
            req["header"].append({"key": "Content-Type", "value": "application/json"})
            req["body"] = {"mode": "raw", "raw": json.dumps(ej, ensure_ascii=False, indent=2),
                           "options": {"raw": {"language": "json"}}}
    return req

items = []
for ruta, ops in spec["paths"].items():
    for metodo, op in ops.items():
        req = peticion(metodo.upper(), ruta, op, "318")
        respuestas = []
        for codigo, r in op["responses"].items():
            r = resolver(r)
            cont = r["content"]
            tipo = next(iter(cont))
            ej = cont[tipo].get("example")
            cab = [{"key": "Content-Type", "value": tipo}]
            if int(codigo) == 201:
                cab.append({"key": "Location", "value": "/api/v1/postulaciones/318"})
            if "headers" in r and "Retry-After" in r["headers"]:
                cab.append({"key": "Retry-After", "value": "5"})
            respuestas.append({
                "name": f'{codigo} {r["description"].strip().splitlines()[0]}'[:90],
                "originalRequest": req,
                "status": ESTADOS[int(codigo)], "code": int(codigo), "_postman_previewlanguage": "json",
                "header": cab, "cookie": [],
                "body": json.dumps(ej, ensure_ascii=False, indent=2)})
        items.append({"name": op["summary"], "request": req, "response": respuestas})

coleccion = {
    "info": {"_postman_id": str(uuid.uuid5(uuid.NAMESPACE_URL, "ga-tl-03-john-silva")),
             "name": "GA-TL-03 - API de postulaciones del SSDC (John Silva)",
             "description": "Cinco operaciones del contrato api/openapi.yaml. Usa las variables de entorno "
                            "baseUrl y token. Los ejemplos de solicitud y respuesta son los del contrato.",
             "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"},
    "auth": {"type": "bearer", "bearer": [{"key": "token", "value": "{{token}}", "type": "string"}]},
    "item": items}

entorno = {"id": str(uuid.uuid5(uuid.NAMESPACE_URL, "ga-tl-03-john-silva-env")),
           "name": "GA-TL-03 - local (John Silva)",
           "values": [{"key": "baseUrl", "value": "http://localhost:8000", "type": "default", "enabled": True},
                      {"key": "token", "value": "", "type": "secret", "enabled": True}],
           "_postman_variable_scope": "environment"}

(raiz / "api" / "postulaciones.postman_collection.json").write_text(
    json.dumps(coleccion, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(raiz / "api" / "postulaciones.postman_environment.json").write_text(
    json.dumps(entorno, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("endpoints:", len(items), "respuestas:", sum(len(i["response"]) for i in items))
