# src/adapters/inbound/http_router.py

from fastapi import APIRouter, HTTPException
from src.application.commands import CreateNoteCommand
from src.application.services.note_service import NoteService
from src.adapters.outbound.memory_repository import InMemoryNoteRepository

# Crear el router de FastAPI
router = APIRouter()

# Crear la instancia del servicio con el repositorio en memoria
repository = InMemoryNoteRepository()
service = NoteService(repository)


@router.post("/notes")
def create_note(command: CreateNoteCommand):
    """
    Crea una nueva nota.
    """
    note = service.create_note(command)
    return {"message": "Nota creada exitosamente", "note": note}


@router.get("/notes")
def list_notes():
    """
    Lista todas las notas existentes.
    """
    return service.list_notes()


@router.delete("/notes/{note_id}")
def delete_note(note_id: int):
    """
    Elimina una nota por su ID.
    """
    success = service.delete_note(note_id)
    if not success:
        raise HTTPException(status_code=404, detail="Nota no encontrada")
    return {"message": f"Nota con ID {note_id} eliminada correctamente"}
