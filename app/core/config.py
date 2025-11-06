# app/core/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Configuración mínima de la app (extensible con env vars más adelante)
    app_name: str = "Modular API con Inventory, Products y Orders (nivel pro)"
    debug: bool = True

settings = Settings()

