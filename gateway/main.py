"""Gateway mínimo del SSDC; las rutas protegidas se incorporarán por etapas."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(
    title="Gateway del SSDC distribuido",
    version="2.0.0",
    description="Punto de entrada HTTP del SSDC distribuido.",
)


def _problem(
    request: Request,
    *,
    status: int,
    error_type: str,
    title: str,
    detail: str,
    extra: dict | None = None,
) -> JSONResponse:
    """Construye errores con el formato RFC 9457 acordado por el equipo."""
    body = {
        "type": f"/errores/{error_type}",
        "title": title,
        "status": status,
        "detail": detail,
        "instance": request.url.path,
    }
    if extra:
        body.update(extra)
    return JSONResponse(
        status_code=status,
        content=body,
        media_type="application/problem+json",
    )


@app.exception_handler(StarletteHTTPException)
async def handle_http_error(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """Traduce los errores HTTP conocidos al catálogo del contrato de integración."""
    catalog = {
        401: ("no-autenticado", "No autenticado", "Se requiere autenticación."),
        403: ("prohibido", "Prohibido", "El rol no tiene acceso a esta ruta."),
        404: ("no-encontrado", "No encontrado", "La ruta o el recurso no existe."),
        409: ("ya-publicada", "Conflicto", "La operación no se puede completar en el estado actual."),
        429: ("limite-superado", "Límite superado", "Se excedió el límite de solicitudes."),
        503: ("servicio-no-disponible", "Servicio no disponible", "El servicio no está disponible."),
    }
    entry = catalog.get(exc.status_code)
    if entry is None:
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
    error_type, title, default_detail = entry
    detail = exc.detail if isinstance(exc.detail, str) else default_detail
    return _problem(
        request,
        status=exc.status_code,
        error_type=error_type,
        title=title,
        detail=detail,
    )


@app.exception_handler(RequestValidationError)
async def handle_validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    errors = [
        {
            "campo": ".".join(str(part) for part in error["loc"][1:]),
            "motivo": error["msg"],
        }
        for error in exc.errors()
    ]
    return _problem(
        request,
        status=422,
        error_type="validacion",
        title="Error de validación",
        detail="El cuerpo o los parámetros de la solicitud no son válidos.",
        extra={"errores": errors},
    )


@app.get("/health", tags=["Salud"], summary="Estado del gateway")
async def health() -> dict[str, str]:
    """Endpoint público usado por Docker y por las verificaciones del equipo."""
    return {"servicio": "gateway", "estado": "ok"}
