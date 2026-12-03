"""Emisión y verificación de tokens (sección 3 del contrato).

- Acceso: JWT RS256 de 15 minutos con iss, sub, rol, iat, exp y jti.
- Refresh: JWT RS256 de 7 días con typ=refresh. En la base se guarda solo
  el SHA-256 del token. Al usarlo se revoca y se emite un par nuevo.
"""
import hashlib
import uuid
from datetime import timedelta

import bcrypt
import jwt

from app import claves, config
from app.db import RefreshToken, Usuario, ahora


def hash_clave(clave: str) -> str:
    return bcrypt.hashpw(clave.encode(), bcrypt.gensalt()).decode()


def verificar_clave(clave: str, clave_hash: str) -> bool:
    return bcrypt.checkpw(clave.encode(), clave_hash.encode())


def hash_refresh(token: str) -> str:
    # El refresh es un valor largo y aleatorio: SHA-256 basta para no
    # guardarlo en claro (bcrypt además corta en 72 bytes y el JWT es más largo).
    return hashlib.sha256(token.encode()).hexdigest()


def _firmar(claims: dict) -> str:
    return jwt.encode(claims, claves.clave_privada_pem, algorithm="RS256",
                      headers={"kid": config.KID})


def emitir_par(sesion, usuario: Usuario) -> dict:
    """Emite un token de acceso y un refresh, y guarda el hash del refresh."""
    momento = ahora()

    acceso = _firmar({
        "iss": config.JWT_ISSUER,
        "sub": str(usuario.id),
        "rol": usuario.rol,
        "iat": momento,
        "exp": momento + timedelta(minutes=config.JWT_ACCESS_MINUTES),
        "jti": str(uuid.uuid4()),
    })

    jti_refresh = uuid.uuid4()
    expira = momento + timedelta(days=config.JWT_REFRESH_DAYS)
    refresh = _firmar({
        "iss": config.JWT_ISSUER,
        "sub": str(usuario.id),
        "typ": "refresh",
        "iat": momento,
        "exp": expira,
        "jti": str(jti_refresh),
    })
    sesion.add(RefreshToken(jti=jti_refresh, usuario_id=usuario.id,
                            hash=hash_refresh(refresh), expira_en=expira))

    return {
        "accessToken": acceso,
        "refreshToken": refresh,
        "tokenType": "Bearer",
        "expiresIn": config.JWT_ACCESS_MINUTES * 60,
    }


def leer_refresh(token: str) -> dict | None:
    """Verifica firma, emisor, vencimiento y tipo. Devuelve los claims o None."""
    try:
        claims = jwt.decode(
            token, claves.clave_publica_pem, algorithms=["RS256"],
            issuer=config.JWT_ISSUER, options={"require": ["exp", "jti", "sub"]},
        )
    except jwt.PyJWTError:
        return None
    return claims if claims.get("typ") == "refresh" else None