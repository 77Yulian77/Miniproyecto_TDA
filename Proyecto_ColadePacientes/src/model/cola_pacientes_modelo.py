"""
DESCRIPCIÓN:
    Implementa el TDA ColaPacientesModelo usando una lista enlazada de nodos.
    Cada nodo contiene el nombre de un paciente.
    La cola sigue el principio FIFO (primero en entrar, primero en salir).
    Aplica conceptos de variable dinámica, puntero y variables huérfanas.
"""

from src.model.nodo_paciente import NodoPaciente

class ColaPacientesModelo:
    """
    Tipo de Dato Abstracto (TDA) que modela una cola de pacientes.
    
    Atributos:
        frente (NodoPaciente o None): Puntero al primer nodo (paciente en espera).
        final (NodoPaciente o None): Puntero al último nodo (último paciente ingresado).
    
    Operaciones:
        esta_vacia() → bool
        encolar(nombre) → None
        desencolar() → str o None
        ver_siguiente() → str o None
        contar() → int
    """

    def __init__(self):
        """Inicializa la cola vacía."""
        self.frente = None
        self.final = None

    def esta_vacia(self):
        """
        Verifica si la cola está vacía.
        
        Returns:
            bool: True si la cola está vacía, False en otro caso.
        """
        return self.frente is None

    def encolar(self, nombre):
        """
        Agrega un nuevo paciente al final de la cola.
        
        Args:
            nombre (str): Nombre del paciente.
        """
        nuevo_nodo = NodoPaciente(nombre)
        if self.esta_vacia():
            self.frente = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
        self.final = nuevo_nodo

    def desencolar(self):
        """
        Elimina y retorna el nombre del paciente que está al inicio de la cola.
        
        Returns:
            str o None: Nombre del paciente desencolado, o None si la cola está vacía.
        """
        if self.esta_vacia():
            return None
        nombre = self.frente.nombre
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None  # La cola quedó vacía
        return nombre

    def ver_siguiente(self):
        """
        Retorna el nombre del paciente que está al inicio de la cola, sin eliminarlo.
        
        Returns:
            str o None: Nombre del siguiente paciente, o None si la cola está vacía.
        """
        if self.esta_vacia():
            return None
        return self.frente.nombre

    def contar(self):
        """
        Cuenta el número de pacientes en la cola.
        
        Returns:
            int: Número de pacientes.
        """
        contador = 0
        actual = self.frente
        while actual is not None:
            contador += 1
            actual = actual.siguiente
        return contador