"""Servicio identidad del SSDC distribuido.

Autentica usuarios y emite el JWT según docs/contrato-integracion.md
(secciones 3 y 5). Es el único servicio que conoce las contraseñas y la
clave privada del JWT.
"""
import uuid
from contextlib import asynccontextmanager
from datetime import timezone

from fastapi import FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import select

from app import claves, config, tokens
from app.db import RefreshToken, SessionLocal, Usuario, ahora, crear_tablas
from app.errores import ErrorProblema, registrar_manejadores

ROLES = ("ADMINISTRADOR", "REVISOR", "EVALUADOR", "POSTULANTE")


def crear_admin_inicial() -> None:
    """Crea el usuario de ADMIN_USUARIO / ADMIN_CLAVE si todavía no existe."""
    with SessionLocal.begin() as sesion:
        existe = sesion.scalar(select(Usuario).where(Usuario.usuario == config.ADMIN_USUARIO))
        if existe is None:
            sesion.add(Usuario(usuario=config.ADMIN_USUARIO,
                               clave_hash=tokens.hash_clave(config.ADMIN_CLAVE),
                               rol="ADMINISTRADOR"))


@asynccontextmanager
async def ciclo_de_vida(_: FastAPI):
    claves.cargar_o_generar()
    crear_tablas()
    crear_admin_inicial()
    yield


app = FastAPI(title="SSDC - identidad", version="2.0.0", lifespan=ciclo_de_vida)
registrar_manejadores(app)


class SolicitudLogin(BaseModel):
    usuario: str = Field(min_length=1, max_length=100)
    clave: str = Field(min_length=1, max_length=72)


class SolicitudRefresh(BaseModel):
    refreshToken: str = Field(min_length=1)


def _credenciales_invalidas() -> ErrorProblema:
    return ErrorProblema(401, "credenciales-invalidas", "Credenciales inválidas",
                         "El usuario o la clave no son correctos.")


def _refresh_invalido() -> ErrorProblema:
    return ErrorProblema(401, "refresh-invalido", "Refresh inválido",
                         "El token de renovación está vencido, revocado o no existe. Inicie sesión de nuevo.")


@app.get("/health")
def health() -> dict:
    return {"servicio": "identidad", "estado": "ok"}


@app.post("/api/v1/auth/login")
def login(datos: SolicitudLogin) -> dict:
    with SessionLocal.begin() as sesion:
        usuario = sesion.scalar(select(Usuario).where(Usuario.usuario == datos.usuario))
        # Mismo error si el usuario no existe o la clave falla: no se revela cuál.
        if usuario is None or not usuario.activo or not tokens.verificar_clave(datos.clave, usuario.clave_hash):
            raise _credenciales_invalidas()
        return tokens.emitir_par(sesion, usuario)


@app.post("/api/v1/auth/refresh")
def refresh(datos: SolicitudRefresh) -> dict:
    claims = tokens.leer_refresh(datos.refreshToken)
    if claims is None:
        raise _refresh_invalido()

    with SessionLocal.begin() as sesion:
        guardado = sesion.get(RefreshToken, uuid.UUID(claims["jti"]))
        if (guardado is None or guardado.revocado
                or guardado.hash != tokens.hash_refresh(datos.refreshToken)
                or guardado.expira_en.replace(tzinfo=timezone.utc) <= ahora()):
            raise _refresh_invalido()

        usuario = sesion.get(Usuario, guardado.usuario_id)
        if usuario is None or not usuario.activo:
            raise _refresh_invalido()

        # Rotación: el refresh usado queda revocado y se emite un par nuevo.
        guardado.revocado = True
        return tokens.emitir_par(sesion, usuario)


@app.get("/api/v1/auth/public-key")
def clave_publica() -> dict:
    return {"alg": "RS256", "kid": config.KID, "pem": claves.clave_publica_pem}