from typing import List, Optional, Dict
from ....domain.models import Note as DomainNote
from ....domain.ports import NoteRepository
from threading import RLock

class InMemoryNoteRepository(NoteRepository):
    def __init__(self):
        self.storage: Dict[str, DomainNote] = {}
        self.lock = RLock()

    def save(self, note: DomainNote) -> None:
        with self.lock:
            self.storage[note.id] = note

    def list_all(self) -> List[DomainNote]:
        with self.lock:
            # ordenar por created_at descendente
            return sorted(list(self.storage.values()), key=lambda n: n.created_at, reverse=True)

    def find_by_id(self, id: str) -> Optional[DomainNote]:
        with self.lock:
            return self.storage.get(id)

    def delete_by_id(self, id: str) -> None:
        with self.lock:
            if id in self.storage:
                del self.storage[id]
