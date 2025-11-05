# src/adapters/outbound/memory_repository.py
# Implementación del Puerto NoteRepositoryPort

from src.domain.ports import NoteRepositoryPort 
from src.domain.models import Note              
from typing import Optional

# Almacenamiento simple en memoria
notes_db = {} 

class InMemoryNoteRepository(NoteRepositoryPort):
    def save(self, note: Note) -> Note:
        # Lógica para guardar/actualizar
        notes_db[note.id] = note
        return note

    def get_by_id(self, note_id: str) -> Optional[Note]:
        # Implementación del método abstracto 'get_by_id'
        return notes_db.get(note_id)

    def delete(self, note_id: str) -> bool:
        # Implementación del método abstracto 'delete'
        if note_id in notes_db:
            del notes_db[note_id]
            return True
        return False
