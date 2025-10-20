"""
DESCRIPCIÓN:
    Define la clase NodoPaciente para estructuras dinámicas.
    Cada nodo contiene el nombre del paciente y un puntero al siguiente nodo.
"""

class NodoPaciente:
    """
    Clase que representa un nodo simplemente enlazado.
    
    Atributos:
        nombre (str): Nombre del paciente.
        siguiente (NodoPaciente o None): Puntero al siguiente nodo.
    """

    def __init__(self, nombre):
        """Inicializa un nodo con nombre y sin enlace."""
        self.nombre = nombre
        self.siguiente = None