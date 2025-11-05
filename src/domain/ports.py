# src/domain/ports.py
# Aquí se definen las interfaces (Puertos) de la Arquitectura Hexagonal.

from abc import ABC, abstractmethod
from typing import Optional, List
from .models import Note # Asumimos que Note está en models.py

class NoteRepositoryPort(ABC):
    """
    Puerto de Salida (Driven) para interactuar con el almacenamiento.
    Cualquier Adaptador de Salida debe implementar estos métodos.
    """

    @abstractmethod
    def save(self, note: Note) -> Note:
        """Guarda o actualiza una nota."""
        pass

    @abstractmethod
    def get_by_id(self, note_id: str) -> Optional[Note]:
        """Obtiene una nota por su ID."""
        pass
    
    @abstractmethod
    def delete(self, note_id: str) -> bool:
        """Elimina una nota por su ID."""
        pass
    
    # Añade aquí cualquier otro método que tu lógica de negocio necesite
