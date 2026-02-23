# El Laberinto: Silvestre vs Piolín 

Este es un juego de estrategia por turnos desarrollado en Python. Implementa un algoritmo de Inteligencia Artificial (**Minimax**) para simular el comportamiento de persecución y evasión en un tablero tipo laberinto.

##  Descripción

El juego enfrenta a dos personajes icónicos:
* **Silvestre (S):** El cazador. Su objetivo es atrapar a Piolín.
* **Piolín (P):** La presa. Su objetivo es llegar al Queso (Q) sin ser atrapado.

El usuario puede elegir controlar a cualquiera de los dos personajes, mientras que la computadora controlará al oponente utilizando un algoritmo de búsqueda de árbol (Minimax) con una profundidad de predicción de 5 movimientos.

##  Requisitos

* Python 3.x instalado.
* No requiere librerías externas (usa `random` y `time` que vienen por defecto).

##  Cómo jugar

1.  Ejecuta el script en tu terminal:
    ```bash
    python nombre_de_tu_archivo.py
    ```
2.  Selecciona tu personaje:
    * Presiona `1` para ser **Silvestre**.
    * Presiona `2` para ser **Piolín**.
3.  Usa las teclas **W, A, S, D** para moverte y presiona Enter:
    * `W`: Arriba
    * `S`: Abajo
    * `A`: Izquierda
    * `D`: Derecha

##  Inteligencia Artificial

La IA utiliza el algoritmo **Minimax**:
* **Profundidad:** 5 (La IA "imagina" 5 turnos hacia el futuro).
* **Heurística de Silvestre:** Busca minimizar la *Distancia Manhattan* hacia Piolín.
* **Heurística de Piolín:** Busca maximizar su distancia con Silvestre mientras minimiza su distancia con el Queso.

##  Personalización

Puedes modificar las variables en el método `__init__` para cambiar:
* El tamaño del tablero (`self.filas`, `self.columnas`).
* La cantidad de obstáculos (`self.numero_obstaculos`).
* La duración del juego (`self.maximo_turnos`).

---
Creado como proyecto educativo de algoritmos de búsqueda.