from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import Depends, HTTPException
from starlette.exceptions import HTTPException as StarletteHTTPException
import time
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.routers.inventory_router import router as inventory_router
from app.routers.products_router import router as products_router
from app.routers.orders_router import router as orders_router
from app.core.middleware import log_requests
from app.core.helpers import standard_response

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API consolidada con config, middleware, respuestas estándar y manejo global de errores"
)

# Middleware
app.middleware("http")(log_requests)

#Register routers
app.include_router(orders_router)
app.include_router(products_router)
app.include_router(inventory_router)

# Handlers globales (centralizados)
register_exception_handlers(app)

@app.exception_handler(StarletteHTTPException)
async def http_exc_handler(request, exc):
    # 404, 500, etc. con formato uniforme
    return JSONResponse(
        status_code=exc.status_code,
        content=standard_response("error", message=str(exc.detail))
    )

@app.exception_handler(RequestValidationError)
async def validation_exc_handler(request, exc):
    # 422 de validación con detalle de errores
    return JSONResponse(
        status_code=422,
        content=standard_response("fail", data=exc.errors(), message="Validation error")
    )

@app.get("/")
def root():
    return {"message": "API running successfully"}

# Diagnóstico

app_start = time.time()
request_counter = {"count": 0}

def count_request():
    # Incrementa el contador y devuelve el total
    request_counter["count"] += 1
    return request_counter["count"]

@app.get("/status")
def get_status(total: int = Depends(count_request)):
    # Uptime + número total de solicitudes con respuesta estándar
    uptime = int(time.time() - app_start)
    return standard_response(
        "success",
        data={"service": settings.app_name, "uptime": uptime, "total_requests": total},
        message="running"
    )

@app.get("/simulate-crash")
def simulate_crash():
    # Error 500 simulado para probar logs y handlers
    raise HTTPException(status_code=500, detail="Simulated crash")




