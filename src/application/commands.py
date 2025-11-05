# src/application/commands.py
# Comandos de la capa de aplicación

from pydantic import BaseModel
from typing import Optional

# Clase que FastAPI espera para validar el cuerpo de la solicitud POST
class CreateNoteCommand(BaseModel):
    title: str
    content: str
    # Opcional: añade cualquier otro campo que necesites en el comando
