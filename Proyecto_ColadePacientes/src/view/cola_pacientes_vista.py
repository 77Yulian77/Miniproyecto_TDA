"""
DESCRIPCIÓN:
    Vista del patrón MVC para la cola de pacientes.
    Maneja toda la interacción con el usuario.
"""

class ColaPacientesVista:
    """Clase estática para manejar la interfaz de usuario."""

    @staticmethod
    def mostrar_menu():
        print("\n" + "="*30)
        print("      COLA DE PACIENTES")
        print("="*30)
        print("1. Agregar paciente")
        print("2. Atender paciente")
        print("3. Ver siguiente paciente")
        print("4. Contar pacientes")
        print("5. Salir")

    @staticmethod
    def pedir_nombre():
        return input("Nombre del paciente: ").strip()

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(mensaje)