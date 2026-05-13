from abc import abstractmethod
from .base import EntidadBase
from .excepciones import ServicioNoDisponibleError
from utils.logger import log

class Servicio(EntidadBase):
    """Clase abstracta para todos los servicios"""
    
    def __init__(self, id_servicio: str, nombre: str, precio_base: float):
        super().__init__(id_servicio)
        self._nombre = nombre
        self._precio_base = precio_base
        self._disponible = True
    
    @abstractmethod
    def calcular_costo(self, **kwargs) -> float:
        """Calcula el costo del servicio"""
        pass
    
    @abstractmethod
    def descripcion(self) -> str:
        """Devuelve descripción del servicio"""
        pass
    
    def validar(self) -> bool:
        return self._precio_base > 0 and bool(self._nombre)
    
    @property
    def disponible(self):
        return self._disponible
    
    def reservar(self):
        if not self._disponible:
            raise ServicioNoDisponibleError(f"El servicio '{self._nombre}' no está disponible")
        log.info(f"Servicio reservado: {self._nombre}")


class ReservaSalas(Servicio):
    """Servicio de reserva de salas"""
    
    def __init__(self, id_servicio: str, nombre: str, precio_base: float, capacidad: int):
        super().__init__(id_servicio, nombre, precio_base)
        self._capacidad = capacidad
    
    def calcular_costo(self, horas: int = 1, **kwargs) -> float:
        """Sobrecarga: costo = precio_base * horas + costo por capacidad"""
        costo_total = self._precio_base * horas
        if self._capacidad > 50:
            costo_total *= 1.2  # 20% extra para salas grandes
        return round(costo_total, 2)
    
    def descripcion(self) -> str:
        return f"Sala '{self._nombre}' - Capacidad: {self._capacidad} personas - ${self._precio_base}/hora"
    
    def __str__(self):
        return self.descripcion()


class AlquilerEquipos(Servicio):
    """Servicio de alquiler de equipos"""
    
    def __init__(self, id_servicio: str, nombre: str, precio_base: float, requiere_seguro: bool = False):
        super().__init__(id_servicio, nombre, precio_base)
        self._requiere_seguro = requiere_seguro
    
    def calcular_costo(self, dias: int = 1, **kwargs) -> float:
        """Sobrecarga: costo = precio_base * dias + (50 si requiere seguro * dias)"""
        costo_base = self._precio_base * dias
        if self._requiere_seguro:
            costo_base += 50 * dias
        return round(costo_base, 2)
    
    def descripcion(self) -> str:
        seguro = "con seguro incluido" if self._requiere_seguro else "sin seguro"
        return f"Equipo '{self._nombre}' - {seguro} - ${self._precio_base}/día"
    
    def __str__(self):
        return self.descripcion()


class AsesoriasEspecializadas(Servicio):
    """Servicio de asesorías"""
    
    def __init__(self, id_servicio: str, nombre: str, precio_base: float, nivel_experto: str = "Junior"):
        super().__init__(id_servicio, nombre, precio_base)
        self._nivel_experto = nivel_experto
    
    def calcular_costo(self, horas: int = 1, **kwargs) -> float:
        """Sobrecarga: costo varía según nivel del experto"""
        multiplicador = {"Junior": 1.0, "SemiSenior": 1.5, "Senior": 2.0, "Arquitecto": 3.0}
        factor = multiplicador.get(self._nivel_experto, 1.0)
        return round(self._precio_base * horas * factor, 2)
    
    def descripcion(self) -> str:
        return f"Asesoría '{self._nombre}' - Nivel: {self._nivel_experto} - ${self._precio_base}/hora"
    
    def __str__(self):
        return self.descripcion()