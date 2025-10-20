"""DESCRIPCIÓN:
    Controlador del patrón MVC para el semáforo peatonal.
    Coordina modelo y vista.
"""

from src.model.semaforo_modelo import SemaforoModelo
from src.view.semaforo_vista import SemaforoVista

class SemaforoControlador:
    """Clase que implementa la lógica de control del programa."""

    def __init__(self):
        self.modelo = SemaforoModelo()
        self.vista = SemaforoVista()

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = input("Opción: ").strip()

            if opcion == "1":
                estado = self.modelo.obtener_estado()
                self.vista.mostrar_mensaje(f"Estado actual: {estado}")

            elif opcion == "2":
                self.modelo.siguiente_estado()
                estado = self.modelo.obtener_estado()
                self.vista.mostrar_mensaje(f"Estado cambiado a: {estado}")

            elif opcion == "3":
                self.vista.mostrar_mensaje("Gracias por usar el semáforo peatonal!!")
                break

            else:
                self.vista.mostrar_mensaje("Opción inválida.")