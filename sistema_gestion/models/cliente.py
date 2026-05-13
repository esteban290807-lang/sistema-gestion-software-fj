import re
from .base import EntidadBase
from .excepciones import ClienteInvalidoError
from utils.logger import log

class Cliente(EntidadBase):
    """Clase que representa un cliente del sistema"""
    
    def __init__(self, id_cliente: str, nombre: str, email: str, telefono: str):
        super().__init__(id_cliente)
        self._nombre = nombre
        self._email = email
        self._telefono = telefono
        self._validar_datos()
        log.info(f"Cliente creado exitosamente: {self._nombre} (ID: {id_cliente})")
    
    def _validar_datos(self):
        """Validación interna de datos del cliente"""
        if not self._nombre or len(self._nombre.strip()) < 3:
            raise ClienteInvalidoError(f"Nombre inválido: '{self._nombre}' - mínimo 3 caracteres")
        
        # Validación de email con regex simple
        patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron_email, self._email):
            raise ClienteInvalidoError(f"Email inválido: '{self._email}'")
        
        # Validación de teléfono (al menos 7 dígitos)
        if not self._telefono or len(self._telefono) < 7:
            raise ClienteInvalidoError(f"Teléfono inválido: '{self._telefono}' - mínimo 7 dígitos")
    
    def validar(self) -> bool:
        try:
            self._validar_datos()
            return True
        except ClienteInvalidoError:
            return False
    
    # Getters
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def email(self):
        return self._email
    
    @property
    def telefono(self):
        return self._telefono
    
    def __str__(self):
        return f"Cliente: {self._nombre} | Email: {self._email} | Tel: {self._telefono}"