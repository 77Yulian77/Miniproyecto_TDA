"""
DESCRIPCIÓN:
    Implementa el TDA SemaforoModelo para un semáforo peatonal.
    Usa variables estáticas: los estados son fijos y definidos en tiempo de compilación.
    Conceptos: variable estática, TDA, sin estructuras dinámicas.
"""

class SemaforoModelo:
    """
    Tipo de Dato Abstracto (TDA) que modela un semáforo peatonal.
    
    Atributos:
        estados (list): Lista de estados válidos [ROJO, AMARILLO, VERDE].
        estado_actual (str): Estado actual del semáforo.
    
    Operaciones:
        obtener_estado() → str
        siguiente_estado() → None
    """

    def __init__(self):
        """Inicializa el semáforo en estado ROJO."""
        self.estados = ["ROJO", "AMARILLO", "VERDE"]
        self.estado_actual = self.estados[0]  # Comienza en ROJO

    def obtener_estado(self):
        """
        Retorna el estado actual del semáforo.
        
        Returns:
            str: Estado actual (ROJO, AMARILLO o VERDE).
        """
        return self.estado_actual

    def siguiente_estado(self):
        """
        Cambia el estado actual al siguiente en orden cíclico.
        Ejemplo: ROJO → AMARILLO → VERDE → ROJO → ...
        """
        indice_actual = self.estados.index(self.estado_actual)
        indice_siguiente = (indice_actual + 1) % len(self.estados)
        self.estado_actual = self.estados[indice_siguiente]