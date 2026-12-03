"""Par de claves RSA del JWT.

identidad genera el par la primera vez que arranca y lo guarda en el
volumen identidad-claves (/claves). La privada nunca sale de este
servicio ni del volumen; la pública se entrega por GET /api/v1/auth/public-key.
"""
import os
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from app import config

_RUTA_PRIVADA = Path(config.CLAVES_DIR) / "privada.pem"
_RUTA_PUBLICA = Path(config.CLAVES_DIR) / "publica.pem"

clave_privada_pem: bytes = b""
clave_publica_pem: str = ""


def cargar_o_generar() -> None:
    global clave_privada_pem, clave_publica_pem

    if not _RUTA_PRIVADA.exists():
        privada = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        pem_privada = privada.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
        pem_publica = privada.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        # La privada solo la puede leer el usuario del contenedor.
        descriptor = os.open(_RUTA_PRIVADA, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, "wb") as archivo:
            archivo.write(pem_privada)
        _RUTA_PUBLICA.write_bytes(pem_publica)

    clave_privada_pem = _RUTA_PRIVADA.read_bytes()
    clave_publica_pem = _RUTA_PUBLICA.read_text()