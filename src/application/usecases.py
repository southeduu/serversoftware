from typing import List
from ..domain.models import Note
from ..domain.ports import NoteRepository
from .commands import CreateNoteCommand

class CreateNoteUseCase:
    def __init__(self, repo: NoteRepository):
        self.repo = repo

    def execute(self, cmd: CreateNoteCommand) -> Note:
        note = Note.create(cmd.title, cmd.content, cmd.category)
        self.repo.save(note)
        return note

class ListNotesUseCase:
    def __init__(self, repo: NoteRepository):
        self.repo = repo

    def execute(self) -> List[Note]:
        return self.repo.list_all()

class DeleteNoteUseCase:
    def __init__(self, repo: NoteRepository):
        self.repo = repo

    def execute(self, id: str) -> None:
        existing = self.repo.find_by_id(id)
        if existing is None:
            # Silencioso: no error para id inexistente (podemos ajustar)
            return
        self.repo.delete_by_id(id)
