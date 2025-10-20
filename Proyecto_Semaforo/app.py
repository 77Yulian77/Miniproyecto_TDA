"""
PUNTO DE ENTRADA PRINCIPAL
Ejecuta la aplicación del TDA SemaforoModelo.
"""

from src.controller.semaforo_controlador import SemaforoControlador

def main():
    app = SemaforoControlador()
    app.ejecutar()

if __name__ == "__main__":
    main()