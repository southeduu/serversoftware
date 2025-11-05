# main.py
# Punto de entrada de la aplicación FastAPI

from fastapi import FastAPI
from src.adapters.inbound.http_router import router as notes_router

# 1. Crear la instancia principal de la aplicación
app = FastAPI(
    title="Servicio de Notas Hexagonal", 
    version="1.0.0"
)

# 2. Incluir el router de notas en la aplicación principal
# Todas las rutas definidas en http_router.py se servirán bajo la ruta raíz /
app.include_router(notes_router)

# Opcional: Ruta de inicio para que no muestre "Not Found"
@app.get("/")
def read_root():
    return {"message": "Servicio de Notas Hexagonal activo"}
