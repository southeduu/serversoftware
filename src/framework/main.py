# src/framework/main.py

from fastapi import FastAPI
from src.adapters.inbound import http_router

app = FastAPI(
    title="Servicio de Notas Hexagonal",
    description="API para gestionar notas con arquitectura hexagonal en Python",
    version="1.0.0"
)

# Incluir las rutas definidas en el router
app.include_router(http_router.router)

# Ruta raíz para prueba
@app.get("/")
def root():
    return {"message": "Bienvenido al Servicio de Notas Hexagonal"}
