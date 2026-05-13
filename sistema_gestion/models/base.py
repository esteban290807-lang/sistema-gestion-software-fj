from abc import ABC, abstractmethod

class EntidadBase(ABC):
    """Clase abstracta que representa cualquier entidad del sistema"""
    
    def __init__(self, id_entidad: str):
        self._id = id_entidad  # Encapsulado
    
    @property
    def id(self):
        return self._id
    
    @abstractmethod
    def validar(self) -> bool:
        """Valida que la entidad sea consistente"""
        pass
    
    @abstractmethod
    def __str__(self) -> str:
        """Representación en string de la entidad"""
        pass