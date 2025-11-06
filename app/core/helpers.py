# app/core/helpers.py
def standard_response(status: str, data=None, message: str | None = None):
    # Devuelve un diccionario uniforme para todas las respuestas
    return {"status": status, "data": data, "message": message}
