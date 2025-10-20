"""
DESCRIPCIÓN:
    Controlador del patrón MVC para la cola de pacientes.
    Coordina modelo y vista.
"""

from src.model.cola_pacientes_modelo import ColaPacientesModelo
from src.view.cola_pacientes_vista import ColaPacientesVista

class ColaPacientesControlador:
    """Clase que implementa la lógica de control del programa."""

    def __init__(self):
        self.modelo = ColaPacientesModelo()
        self.vista = ColaPacientesVista()

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = input("Opción: ").strip()

            if opcion == "1":
                nombre = self.vista.pedir_nombre()
                self.modelo.encolar(nombre)
                self.vista.mostrar_mensaje(f"Paciente '{nombre}' agregado a la cola.")

            elif opcion == "2":
                paciente = self.modelo.desencolar()
                if paciente is not None:
                    self.vista.mostrar_mensaje(f"Se atendió a: {paciente}")
                else:
                    self.vista.mostrar_mensaje("La cola está vacía.")

            elif opcion == "3":
                siguiente = self.modelo.ver_siguiente()
                if siguiente is not None:
                    self.vista.mostrar_mensaje(f"Siguiente paciente: {siguiente}")
                else:
                    self.vista.mostrar_mensaje("La cola está vacía.")

            elif opcion == "4":
                cantidad = self.modelo.contar()
                self.vista.mostrar_mensaje(f" Hay {cantidad} paciente(s) esperando.")

            elif opcion == "5":
                self.vista.mostrar_mensaje("Gracias por usar la cola de pacientes!!")
                break

            else:
                self.vista.mostrar_mensaje("Opción inválida.")