"""
PUNTO DE ENTRADA PRINCIPAL
Ejecuta la aplicación del TDA ColaPacientesModelo.
"""

from src.controller.cola_pacientes_controlador import ColaPacientesControlador

def main():
    app = ColaPacientesControlador()
    app.ejecutar()

if __name__ == "__main__":
    main()