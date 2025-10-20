"""
DESCRIPCIÓN:
    Vista del patrón MVC para el semáforo peatonal.
    Maneja toda la interacción con el usuario.
"""

class SemaforoVista:
    """Clase estática para manejar la interfaz de usuario."""

    @staticmethod
    def mostrar_menu():
        print("\n" + "="*30)
        print("      SEMÁFORO PEATONAL")
        print("="*30)
        print("1. Mostrar estado actual")
        print("2. Cambiar a siguiente estado")
        print("3. Salir")

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(mensaje)