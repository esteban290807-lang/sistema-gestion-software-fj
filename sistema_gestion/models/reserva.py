from enum import Enum
from datetime import datetime
from .excepciones import ReservaInvalidaError
from utils.logger import log

class EstadoReserva(Enum):
    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    CANCELADA = "Cancelada"

class Reserva:
    """Clase que integra cliente, servicio y estado de reserva"""
    
    def __init__(self, id_reserva: str, cliente, servicio, duracion: int):
        self._id = id_reserva
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._estado = EstadoReserva.PENDIENTE
        self._fecha_creacion = datetime.now()
        self._validar_reserva()
        log.info(f"Reserva {id_reserva} creada para {cliente.nombre}")
    
    def _validar_reserva(self):
        if not self._cliente or not self._servicio:
            raise ReservaInvalidaError("Cliente y servicio son obligatorios")
        if self._duracion <= 0:
            raise ReservaInvalidaError(f"Duración inválida: {self._duracion}")
    
    def confirmar(self):
        """Confirma la reserva"""
        if self._estado == EstadoReserva.CANCELADA:
            raise ReservaInvalidaError("No se puede confirmar una reserva cancelada")
        self._estado = EstadoReserva.CONFIRMADA
        self._servicio.reservar()
        log.info(f"Reserva {self._id} confirmada")
    
    def cancelar(self):
        """Cancela la reserva"""
        self._estado = EstadoReserva.CANCELADA
        log.info(f"Reserva {self._id} cancelada")
    
    def procesar(self):
        """Procesa la reserva (calcula costo final)"""
        try:
            # Demostración de diferentes formas de llamar a calcular_costo
            # según el tipo de servicio (polimorfismo)
            costo = self._servicio.calcular_costo(duracion=self._duracion)
            log.info(f"Reserva {self._id} procesada. Costo: ${costo}")
            return costo
        except Exception as e:
            log.exception(f"Error al procesar reserva {self._id}: {e}")
            raise ReservaInvalidaError(f"Error al procesar reserva: {e}")
    
    @property
    def estado(self):
        return self._estado.value
    
    def __str__(self):
        return f"Reserva {self._id} | Cliente: {self._cliente.nombre} | Estado: {self.estado} | Duración: {self._duracion}"