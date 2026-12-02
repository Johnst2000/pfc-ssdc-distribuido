"""Servicio identidad del SSDC distribuido.

Versión mínima: solo expone GET /health para que el compose pueda
levantarlo y comprobar que está saludable. El login, el refresh y la
clave pública se agregan después, según docs/contrato-integracion.md.
"""
from fastapi import FastAPI

app = FastAPI(title="SSDC - identidad", version="2.0.0")


@app.get("/health")
def health() -> dict:
    return {"servicio": "identidad", "estado": "ok"}