class SistemaGestionError(Exception):
    """Excepción base del sistema"""
    pass

class ClienteInvalidoError(SistemaGestionError):
    """Error relacionado con datos de cliente"""
    pass

class ServicioNoDisponibleError(SistemaGestionError):
    """Error cuando un servicio no está disponible"""
    pass

class ReservaInvalidaError(SistemaGestionError):
    """Error en operaciones de reserva"""
    pass

class RecursoDuplicadoError(SistemaGestionError):
    """Error cuando ya existe un recurso"""
    pass