from src.adapters.outbound.in_memory_repo import InMemoryNoteRepository
from src.domain.models import Note
import pytest

def test_save_and_find():
    repo = InMemoryNoteRepository()
    n = Note.create('t','c','cat')
    repo.save(n)
    assert repo.find_by_id(n.id) is not None
    assert len(repo.list_all()) == 1

def test_delete():
    repo = InMemoryNoteRepository()
    n = Note.create('t','c','cat')
    repo.save(n)
    repo.delete_by_id(n.id)
    assert repo.find_by_id(n.id) is None
