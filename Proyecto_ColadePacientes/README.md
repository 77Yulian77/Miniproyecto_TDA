# Proyecto 6: TDA Dinámico – Cola de Pacientes

## Objetivo
Modelar una cola de pacientes en un consultorio médico usando nodos enlazados. Los pacientes se atienden en orden FIFO (primero en llegar, primero en ser atendido).

## Conceptos aplicados
- **Variable dinámica**: los pacientes se crean en tiempo de ejecución.
- **Puntero**: `frente` y `final` almacenan referencias a nodos.
- **Variables huérfanas**: al desencolar, el nodo del paciente atendido queda huérfano y Python lo libera.
- **TDA bien definido**: atributos + operaciones encapsuladas.

## Ejecución
```bash
python app.py