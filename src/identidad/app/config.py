"""Configuración de identidad, leída de variables de entorno.

Los nombres son los de la sección 2 de docs/contrato-integracion.md.
Ningún valor secreto tiene un valor por defecto: si falta, el servicio
no arranca.
"""
import os


def _obligatoria(nombre: str) -> str:
    valor = os.environ.get(nombre)
    if not valor:
        raise RuntimeError(f"Falta la variable de entorno {nombre}")
    return valor


PORT = int(os.environ.get("PORT", "8001"))

DB_HOST = os.environ.get("DB_HOST", "db-identidad")
DB_PORT = int(os.environ.get("DB_PORT", "5432"))
DB_NAME = _obligatoria("DB_NAME")
DB_USER = _obligatoria("DB_USER")
DB_PASSWORD = _obligatoria("DB_PASSWORD")

ADMIN_USUARIO = _obligatoria("ADMIN_USUARIO")
ADMIN_CLAVE = _obligatoria("ADMIN_CLAVE")

JWT_ISSUER = os.environ.get("JWT_ISSUER", "ssdc-identidad")
JWT_ACCESS_MINUTES = int(os.environ.get("JWT_ACCESS_MINUTES", "15"))
JWT_REFRESH_DAYS = int(os.environ.get("JWT_REFRESH_DAYS", "7"))

# Carpeta del volumen identidad-claves (sección 2 del contrato).
CLAVES_DIR = "/claves"
KID = "ssdc-1"