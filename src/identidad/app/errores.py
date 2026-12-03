"""Errores en formato RFC 9457 (sección 6 del contrato)."""
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

TIPO_CONTENIDO = "application/problem+json"


class ErrorProblema(Exception):
    def __init__(self, status: int, tipo: str, titulo: str, detalle: str):
        self.status = status
        self.tipo = tipo
        self.titulo = titulo
        self.detalle = detalle


def respuesta_problema(request: Request, status: int, tipo: str, titulo: str,
                       detalle: str, **extra) -> JSONResponse:
    cuerpo = {
        "type": f"/errores/{tipo}",
        "title": titulo,
        "status": status,
        "detail": detalle,
        "instance": request.url.path,
        **extra,
    }
    return JSONResponse(cuerpo, status_code=status, media_type=TIPO_CONTENIDO)


def registrar_manejadores(app: FastAPI) -> None:
    @app.exception_handler(ErrorProblema)
    async def _problema(request: Request, exc: ErrorProblema):
        return respuesta_problema(request, exc.status, exc.tipo, exc.titulo, exc.detalle)

    # El 422 por defecto de FastAPI no cumple RFC 9457 (sección 6 del contrato).
    @app.exception_handler(RequestValidationError)
    async def _validacion(request: Request, exc: RequestValidationError):
        errores = [
            {
                "campo": ".".join(str(parte) for parte in error["loc"] if parte != "body"),
                "motivo": error["msg"],
            }
            for error in exc.errors()
        ]
        return respuesta_problema(
            request, 422, "validacion", "Datos inválidos",
            "El cuerpo o los parámetros de la solicitud no son válidos.",
            errores=errores,
        )