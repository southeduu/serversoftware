# src/domain/models.py
# Entidad de dominio Note

from uuid import uuid4
from datetime import datetime

class Note:
    """Representa la entidad de dominio Note."""
    def __init__(self, title: str, content: str, note_id: str = None, created_at: datetime = None):
        self.id = note_id if note_id else str(uuid4())
        self.title = title
        self.content = content
        self.created_at = created_at if created_at else datetime.now()
