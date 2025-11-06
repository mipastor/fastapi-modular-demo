from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.helpers import standard_response

# ==========================
# Excepciones de dominio
# ==========================
class AppError(Exception):
    """Base para errores de dominio de la aplicación."""
    def __init__(self, message: str = "Application error", code: str = "app_error"):
        super().__init__(message)
        self.message = message
        self.code = code

class NotFoundError(AppError):
    """Recurso no encontrado (404)."""
    def __init__(self, message: str = "Resource not found", code: str = "not_found"):
        super().__init__(message, code)

class ConflictError(AppError):
    """Conflicto de negocio (409)."""
    def __init__(self, message: str = "Conflict", code: str = "conflict"):
        super().__init__(message, code)

class BadRequestError(AppError):
    """Solicitud inválida (400)."""
    def __init__(self, message: str = "Bad request", code: str = "bad_request"):
        super().__init__(message, code)

class UnauthorizedError(AppError):
    """No autenticado (401)."""
    def __init__(self, message: str = "Unauthorized", code: str = "unauthorized"):
        super().__init__(message, code)

class ForbiddenError(AppError):
    """No autorizado (403)."""
    def __init__(self, message: str = "Forbidden", code: str = "forbidden"):
        super().__init__(message, code)

# ==========================
# Registro de handlers
# ==========================
def register_exception_handlers(app):
    """
    Comentario: registra todos los manejadores de excepciones globales:
    - HTTP de Starlette/FastAPI (404, 405, etc.)
    - Errores de validación (422)
    - Excepciones de dominio (AppError y derivadas)
    - Fallback genérico (500)
    """
    @app.exception_handler(StarletteHTTPException)
    async def http_exc_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content=standard_response("error", data={"code": "http_error"}, message=str(exc.detail)),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exc_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=standard_response("fail", data=exc.errors(), message="Validation error"),
        )

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        # Comentario: mapea tipos de AppError a códigos HTTP
        status_map = {
            "not_found": status.HTTP_404_NOT_FOUND,
            "conflict": status.HTTP_409_CONFLICT,
            "bad_request": status.HTTP_400_BAD_REQUEST,
            "unauthorized": status.HTTP_401_UNAUTHORIZED,
            "forbidden": status.HTTP_403_FORBIDDEN,
            "app_error": status.HTTP_400_BAD_REQUEST,
        }
        http_status = status_map.get(exc.code, status.HTTP_400_BAD_REQUEST)
        return JSONResponse(
            status_code=http_status,
            content=standard_response("error", data={"code": exc.code}, message=exc.message),
        )

    @app.exception_handler(Exception)
    async def unhandled_exc_handler(request: Request, exc: Exception):
        # Comentario: fallback genérico (no revelar detalles internos en producción)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=standard_response("error", data={"code": "unhandled_error"}, message="Internal server error"),
        )

