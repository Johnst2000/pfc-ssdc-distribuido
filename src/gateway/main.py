"""Gateway mínimo del SSDC; las rutas protegidas se incorporarán por etapas."""

from http import HTTPStatus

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
    problem_type: str | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    """Construye errores con el formato RFC 9457 acordado por el equipo."""
    body = {
        "type": problem_type or f"/errores/{error_type}",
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
        headers=headers,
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
        try:
            title = HTTPStatus(exc.status_code).phrase
        except ValueError:
            title = "Error HTTP"
        detail = exc.detail if isinstance(exc.detail, str) else title
        return _problem(
            request,
            status=exc.status_code,
            error_type="",
            title=title,
            detail=detail,
            problem_type="about:blank",
            headers=exc.headers,
        )
    error_type, title, default_detail = entry
    default_http_detail = HTTPStatus(exc.status_code).phrase
    detail = (
        default_detail
        if not isinstance(exc.detail, str) or exc.detail == default_http_detail
        else exc.detail
    )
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


@app.exception_handler(Exception)
async def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
    """Evita exponer detalles internos y conserva el formato RFC 9457 para 500."""
    return _problem(
        request,
        status=500,
        error_type="",
        title="Error interno del servidor",
        detail="Ocurri\u00f3 un error interno.",
        problem_type="about:blank",
    )


@app.get("/health", tags=["Salud"], summary="Estado del gateway")
async def health() -> dict[str, str]:
    """Endpoint público usado por Docker y por las verificaciones del equipo."""
    return {"servicio": "gateway", "estado": "ok"}
