"""
Sistema Integral de Gestión de Clientes, Servicios y Reservas
Software FJ - Demostración de POO y Manejo de Excepciones
"""

import sys
from models.cliente import Cliente
from models.servicio import ReservaSalas, AlquilerEquipos, AsesoriasEspecializadas
from models.reserva import Reserva
from models.excepciones import ClienteInvalidoError, ServicioNoDisponibleError, ReservaInvalidaError
from utils.logger import log

# Almacenamiento en memoria (simula base de datos)
clientes = {}
servicios = {}
reservas = {}


def registrar_cliente():
    """Registra un nuevo cliente con manejo de excepciones"""
    print("\n--- REGISTRO DE CLIENTE ---")
    
    try:
        id_cliente = input("ID del cliente: ").strip()
        if not id_cliente:
            raise ClienteInvalidoError("ID no puede estar vacío")
        
        if id_cliente in clientes:
            raise ClienteInvalidoError(f"Ya existe un cliente con ID '{id_cliente}'")
        
        nombre = input("Nombre completo: ").strip()
        email = input("Email: ").strip()
        telefono = input("Teléfono: ").strip()
        
        cliente = Cliente(id_cliente, nombre, email, telefono)
        clientes[id_cliente] = cliente
        print(f"✅ Cliente '{nombre}' registrado exitosamente!")
        return cliente
        
    except ClienteInvalidoError as e:
        print(f"❌ Error de validación: {e}")
        log.error(f"Fallo al registrar cliente: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log.exception("Error inesperado en registro de cliente")
        return None


def crear_servicio():
    """Crea un servicio con selección de tipo"""
    print("\n--- CREACIÓN DE SERVICIO ---")
    print("1. Reserva de Sala")
    print("2. Alquiler de Equipo")
    print("3. Asesoría Especializada")
    
    try:
        opcion = input("Seleccione tipo de servicio (1-3): ").strip()
        id_servicio = input("ID del servicio: ").strip()
        nombre = input("Nombre del servicio: ").strip()
        precio_base = float(input("Precio base: ").strip())
        
        if precio_base <= 0:
            raise ValueError("El precio base debe ser positivo")
        
        if opcion == "1":
            capacidad = int(input("Capacidad de la sala: "))
            servicio = ReservaSalas(id_servicio, nombre, precio_base, capacidad)
        elif opcion == "2":
            seguro = input("¿Requiere seguro? (s/n): ").lower() == 's'
            servicio = AlquilerEquipos(id_servicio, nombre, precio_base, seguro)
        elif opcion == "3":
            print("Niveles: Junior, SemiSenior, Senior, Arquitecto")
            nivel = input("Nivel del asesor: ").strip()
            servicio = AsesoriasEspecializadas(id_servicio, nombre, precio_base, nivel)
        else:
            raise ValueError("Opción inválida")
        
        servicios[id_servicio] = servicio
        print(f"✅ Servicio '{nombre}' creado exitosamente!")
        return servicio
        
    except ValueError as e:
        print(f"❌ Error en datos: {e}")
        log.error(f"Error en creación de servicio: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log.exception("Error inesperado en creación de servicio")
        return None


def crear_reserva():
    """Crea una reserva integrando cliente y servicio"""
    print("\n--- CREACIÓN DE RESERVA ---")
    
    try:
        if not clientes:
            print("❌ No hay clientes registrados. Registre un cliente primero.")
            return None
        
        if not servicios:
            print("❌ No hay servicios disponibles. Cree un servicio primero.")
            return None
        
        print("\nClientes disponibles:")
        for id_cli, cli in clientes.items():
            print(f"  {id_cli}: {cli.nombre}")
        
        id_cliente = input("ID del cliente: ").strip()
        if id_cliente not in clientes:
            raise ReservaInvalidaError(f"Cliente '{id_cliente}' no encontrado")
        
        print("\nServicios disponibles:")
        for id_serv, serv in servicios.items():
            print(f"  {id_serv}: {serv}")
        
        id_servicio = input("ID del servicio: ").strip()
        if id_servicio not in servicios:
            raise ReservaInvalidaError(f"Servicio '{id_servicio}' no encontrado")
        
        duracion = int(input("Duración (en horas o días según servicio): ").strip())
        if duracion <= 0:
            raise ReservaInvalidaError("La duración debe ser mayor a 0")
        
        id_reserva = f"RES-{len(reservas) + 1}"
        reserva = Reserva(id_reserva, clientes[id_cliente], servicios[id_servicio], duracion)
        
        # Confirmar la reserva automáticamente
        reserva.confirmar()
        costo = reserva.procesar()
        
        reservas[id_reserva] = reserva
        print(f"✅ Reserva '{id_reserva}' creada con éxito! Costo total: ${costo}")
        return reserva
        
    except ReservaInvalidaError as e:
        print(f"❌ Error en reserva: {e}")
        log.error(f"Fallo al crear reserva: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log.exception("Error inesperado en creación de reserva")
        return None


def cancelar_reserva():
    """Cancela una reserva existente"""
    print("\n--- CANCELAR RESERVA ---")
    
    if not reservas:
        print("❌ No hay reservas para cancelar")
        return
    
    print("Reservas activas:")
    for id_res, res in reservas.items():
        print(f"  {id_res}: {res}")
    
    id_reserva = input("ID de la reserva a cancelar: ").strip()
    
    try:
        if id_reserva not in reservas:
            raise ReservaInvalidaError(f"Reserva '{id_reserva}' no encontrada")
        
        reservas[id_reserva].cancelar()
        print(f"✅ Reserva '{id_reserva}' cancelada exitosamente!")
        
    except ReservaInvalidaError as e:
        print(f"❌ Error: {e}")
        log.error(f"Error al cancelar reserva: {e}")


def demostrar_errores():
    """Demuestra el manejo robusto de excepciones con casos inválidos"""
    print("\n=== DEMOSTRACIÓN DE MANEJO DE ERRORES ===")
    
    # Caso 1: Cliente con email inválido
    print("\n[Prueba 1] Intentando crear cliente con email inválido...")
    try:
        cliente_invalido = Cliente("C999", "Test", "email-invalido", "123456789")
    except ClienteInvalidoError as e:
        print(f"  ✅ Excepción capturada correctamente: {e}")
    
    # Caso 2: Cliente con nombre vacío
    print("\n[Prueba 2] Intentando crear cliente sin nombre...")
    try:
        cliente_invalido = Cliente("C998", "", "valid@email.com", "123456789")
    except ClienteInvalidoError as e:
        print(f"  ✅ Excepción capturada correctamente: {e}")
    
    # Caso 3: Servicio con precio negativo
    print("\n[Prueba 3] Intentando crear servicio con precio negativo...")
    try:
        servicio_invalido = ReservaSalas("S999", "Sala Test", -100, 10)
        servicio_invalido.validar()  # Esto debería fallar
    except Exception as e:
        print(f"  ✅ Error detectado: {e}")
    
    # Caso 4: Reserva sin cliente existente
    print("\n[Prueba 4] Intentando reservar con cliente inexistente...")
    try:
        if clientes:
            cliente_prueba = next(iter(clientes.values()))
            if servicios:
                servicio_prueba = next(iter(servicios.values()))
                reserva_prueba = Reserva("RES-DEMO", cliente_prueba, servicio_prueba, 2)
                # Buscar un ID de cliente que no existe
                reserva_invalida = Reserva("RES-BAD", None, servicio_prueba, 1)
    except Exception as e:
        print(f"  ✅ Excepción capturada: {type(e).__name__}: {e}")
    
    print("\n✅ Demostración de errores completada. Revise 'logs/eventos.log' para ver los registros")


def menu_principal():
    """Menú principal del sistema"""
    while True:
        print("\n" + "="*50)
        print("SOFTWARE FJ - SISTEMA DE GESTIÓN")
        print("="*50)
        print("1. Registrar Cliente")
        print("2. Crear Servicio")
        print("3. Crear Reserva")
        print("4. Cancelar Reserva")
        print("5. Ver Clientes")
        print("6. Ver Servicios")
        print("7. Ver Reservas")
        print("8. DEMOSTRACIÓN DE MANEJO DE ERRORES")
        print("9. Salir")
        print("="*50)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            crear_servicio()
        elif opcion == "3":
            crear_reserva()
        elif opcion == "4":
            cancelar_reserva()
        elif opcion == "5":
            if clientes:
                print("\n--- CLIENTES REGISTRADOS ---")
                for c in clientes.values():
                    print(f"  {c}")
            else:
                print("📭 No hay clientes registrados")
        elif opcion == "6":
            if servicios:
                print("\n--- SERVICIOS DISPONIBLES ---")
                for s in servicios.values():
                    print(f"  {s}")
            else:
                print("📭 No hay servicios registrados")
        elif opcion == "7":
            if reservas:
                print("\n--- RESERVAS ---")
                for r in reservas.values():
                    print(f"  {r}")
            else:
                print("📭 No hay reservas registradas")
        elif opcion == "8":
            demostrar_errores()
        elif opcion == "9":
            print("\n👋 ¡Gracias por usar Software FJ!")
            log.info("Sistema cerrado correctamente")
            break
        else:
            print("❌ Opción inválida, intente nuevamente")
            log.warning(f"Opción inválida seleccionada: {opcion}")


def main():
    """Función principal con manejo global de excepciones"""
    log.info("=========================================")
    log.info("INICIANDO SISTEMA DE GESTIÓN SOFTWARE FJ")
    log.info("=========================================")
    
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n⚠️ Ejecución interrumpida por el usuario")
        log.warning("Sistema interrumpido por Ctrl+C")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error crítico: {e}")
        log.critical(f"Error crítico no manejado: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()