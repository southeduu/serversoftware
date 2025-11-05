# src/application/services/note_service.py
# Servicio de Aplicación: Coordina la lógica de negocio y las dependencias.

from src.domain.ports import NoteRepositoryPort
from src.domain.models import Note
from src.application.commands import CreateNoteCommand 

class NoteService:
    def __init__(self, repository: NoteRepositoryPort):
        self.repository = repository

    def create_note(self, command: CreateNoteCommand) -> Note:
        # 1. Crear la entidad de dominio (Note) a partir del Comando (DTO)
        new_note = Note(
            title=command.title,
            content=command.content
        )
        
        # 2. Persistir la entidad a través del Puerto (Repository)
        return self.repository.save(new_note)

