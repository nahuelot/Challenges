import random
import time

class Juegosilvestrepiolin:
    def __init__(self):
        self.filas = 10
        self.columnas = 10
        self.numero_obstaculos = 10
        self.tablero = []
        self.posicion_silvestre = None
        self.posicion_piolin = None
        self.posicion_queso = None
        self.turno = 0
        self.maximo_turnos = 25
        self.jugador_personaje = None

        print("="*40)
        print("EL LABERINTO: Silvestre (S) vs Piolin (P)")
        print("="*40)

    #  ELEGIR PERSONAJE
    def elegir_personaje_jugador(self):
        while True:
            print("\nQuien quieres ser?")
            print("1. Silvestre (S)")
            print("2. Piolin (P)")
            op = input("Elige (1 o 2): ")
            if op == "1":
                self.jugador_personaje = "silvestre"
                break
            elif op == "2":
                self.jugador_personaje = "piolin"
                break

    def generar_laberinto(self):
        # 1. Crear tablero vacio
        self.tablero = [[0 for _ in range(10)] for _ in range(10)]

        # 2. DEFINIR POSICIONES FIJAS
        pos_silvestre_fija = (0, 0)
        pos_piolin_fija = (9, 9)
        pos_queso_fija = (4, 4)

        # 3. Colocar Obstaculos
        count = 0
        while count < self.numero_obstaculos:
            f, c = random.randint(0,9), random.randint(0,9)
            # Evitar posiciones fijas
            if (f,c) not in [pos_silvestre_fija, pos_piolin_fija, pos_queso_fija] and self.tablero[f][c] == 0:
                self.tablero[f][c] = "X"
                count += 1

        # 4. Asignar las posiciones fijas al tablero
        self.posicion_silvestre = pos_silvestre_fija
        self.tablero[pos_silvestre_fija[0]][pos_silvestre_fija[1]] = "S"

        self.posicion_piolin = pos_piolin_fija
        self.tablero[pos_piolin_fija[0]][pos_piolin_fija[1]] = "P"

        self.posicion_queso = pos_queso_fija
        self.tablero[pos_queso_fija[0]][pos_queso_fija[1]] = "Q"

    #  UTIL 
    def imprimir_tablero(self):
        print("\n" + "-"*30)
        for fila in self.tablero:
            linea = ""
            for c in fila:
                if c == "S": linea += " S "
                elif c == "P": linea += " P "
                elif c == "Q": linea += " Q "
                elif c == "X": linea += " X "
                else: linea += " . "
            print(linea)
        print("-"*30)

    def es_valida(self, f, c):
        return 0 <= f < 10 and 0 <= c < 10 and self.tablero[f][c] != "X"

    def movimientos(self, posicion):
        f, c = posicion
        movs = []
        for df, dc in [(-1,0),(1,0),(0,-1),(0,1)]: # Arriba, Abajo, Izq, Der
            nf, nc = f+df, c+dc
            if self.es_valida(nf, nc):
                movs.append((nf,nc))
        return movs

    def dist(self, a, b):
        # Distancia Manhattan
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    #  EVALUACION 
    def eval_silvestre(self):
        # Silvestre quiere minimizar la distancia a Piolin
        return -self.dist(self.posicion_silvestre, self.posicion_piolin)

    def eval_piolin(self):
        # Piolin quiere lejos a Silvestre y cerca al Queso
        return (
            self.dist(self.posicion_piolin, self.posicion_silvestre) * 2 
            - self.dist(self.posicion_piolin, self.posicion_queso) * 3
        )

    # MINIMAX
    def minimax_silvestre(self, depth, maximizando):
        if depth == 0 or self.posicion_silvestre == self.posicion_piolin:
            return self.eval_silvestre(), None

        mejor_mov = None

        if maximizando: # Turno de la IA Silvestre
            mejor = -9999
            opciones = self.movimientos(self.posicion_silvestre)
            if not opciones: return -9999, None

            for m in opciones:
                old = self.posicion_silvestre
                self.posicion_silvestre = m 
                val, _ = self.minimax_silvestre(depth-1, False)
                self.posicion_silvestre = old
                if val > mejor:
                    mejor = val
                    mejor_mov = m
            return mejor, mejor_mov
        
        else: # Turno del oponente (Piolin)
            peor = 9999
            opciones = self.movimientos(self.posicion_piolin)
            if not opciones: return 9999, None

            for m in opciones:
                old = self.posicion_piolin
                self.posicion_piolin = m
                val, _ = self.minimax_silvestre(depth-1, True)
                self.posicion_piolin = old
                peor = min(peor, val)
            return peor, None

    def minimax_piolin(self, depth, maximizando):
        if depth == 0 or self.posicion_piolin == self.posicion_queso or self.posicion_silvestre == self.posicion_piolin:
            return self.eval_piolin(), None

        mejor_mov = None

        if maximizando: # Turno de IA Piolin
            mejor = -9999
            opciones = self.movimientos(self.posicion_piolin)
            if not opciones: return -9999, None

            for m in opciones:
                old = self.posicion_piolin
                self.posicion_piolin = m
                val, _ = self.minimax_piolin(depth-1, False)
                self.posicion_piolin = old
                if val > mejor:
                    mejor = val
                    mejor_mov = m
            return mejor, mejor_mov
        
        else: # Turno del oponente (Silvestre)
            peor = 9999
            opciones = self.movimientos(self.posicion_silvestre)
            if not opciones: return 9999, None

            for m in opciones:
                old = self.posicion_silvestre
                self.posicion_silvestre = m
                val, _ = self.minimax_piolin(depth-1, True)
                self.posicion_silvestre = old
                peor = min(peor, val)
            return peor, None

    # MOVIMIENTOS
    def mover_silvestre_ia(self):
        print("Silvestre pensando...")
        # Profundidad 6
        _, mov = self.minimax_silvestre(6, True) 
        if mov:
            self.actualizar("silvestre", mov)
        else:
            print("Silvestre no tiene movimientos validos.")

    def mover_piolin_ia(self):
        print("Piolin pensando...")
        # Profundidad 5
        _, mov = self.minimax_piolin(6, True)
        if mov:
            self.actualizar("piolin", mov)
        else:
            print("Piolin no tiene movimientos validos.")

    def mover_jugador(self, personaje):
        while True:
            if personaje == "silvestre":
                f_actual, c_actual = self.posicion_silvestre
            else:
                f_actual, c_actual = self.posicion_piolin

            m = input(f"Mueve a {personaje} (WASD): ").lower()
            
            nf, nc = f_actual, c_actual 

            if m=="w": nf = f_actual - 1
            elif m=="s": nf = f_actual + 1
            elif m=="a": nc = c_actual - 1
            elif m=="d": nc = c_actual + 1
            else: 
                print("Usa W, A, S o D")
                continue

            if self.es_valida(nf,nc):
                self.actualizar(personaje, (nf,nc))
                break
            else:
                print("Movimiento invalido (Pared o fuera del mapa)")

    def actualizar(self, personaje, nueva_pos):
        if personaje=="silvestre":
            self.tablero[self.posicion_silvestre[0]][self.posicion_silvestre[1]] = 0
            self.posicion_silvestre = nueva_pos
            self.tablero[nueva_pos[0]][nueva_pos[1]] = "S"
        else:
            self.tablero[self.posicion_piolin[0]][self.posicion_piolin[1]] = 0
            self.posicion_piolin = nueva_pos
            self.tablero[nueva_pos[0]][nueva_pos[1]] = "P"

    def jugar(self):
        self.elegir_personaje_jugador()
        self.generar_laberinto()

        print("\nCOMIENZA!")
        print(f"Objetivo: Silvestre (S) debe atrapar a Piolin (P).")
        print(f"Objetivo: Piolin (P) debe llegar al Queso (Q).")

        while self.turno < self.maximo_turnos:
            self.imprimir_tablero()
            print(f"Turno {self.turno + 1}/{self.maximo_turnos}")

            # Turno de Silvestre
            if self.jugador_personaje == "silvestre":
                self.mover_jugador("silvestre")
            else:
                self.mover_silvestre_ia()
            
            # Verificar captura
            if self.posicion_silvestre == self.posicion_piolin: 
                self.imprimir_tablero()
                print("Silvestre atrapo a Piolin! Gana Silvestre.")
                return

            # Turno de Piolin
            if self.jugador_personaje == "piolin":
                self.mover_jugador("piolin")
            else:
                self.mover_piolin_ia()

            # Verificar captura (choque) o queso
            if self.posicion_silvestre == self.posicion_piolin:
                self.imprimir_tablero()
                print("Piolin se choco con Silvestre! Gana Silvestre.")
                return
            
            if self.posicion_piolin == self.posicion_queso:
                self.imprimir_tablero()
                print("Piolin llego al queso! Gana Piolin.")
                return

            self.turno += 1

        print("Se acabaron los turnos. Empate.")

# Ejecutar
if __name__ == "__main__":
    juego = Juegosilvestrepiolin()
    juego.jugar()