# app/core/middleware.py
import time
from fastapi import Request

async def log_requests(request: Request, call_next):
    # Log simple: método, ruta, status y duración
    start = time.time()
    response = await call_next(request)
    elapsed = (time.time() - start) * 1000
    print(f"{request.method} {request.url.path} -> {response.status_code} ({elapsed:.1f} ms)")
    return response
