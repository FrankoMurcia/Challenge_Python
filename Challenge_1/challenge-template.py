import random
import os 
import time

#Variables global del tablero
tablero = []
minas = []
reveladas = []
filas_cols = 0
filas = 0
columnas = 0
num_minas = 0
primer_movimiento = True


def generar_minas(filas_cols, num_minas):
    """
    Función para generar el tablero con las minas
    """
    global minas
    minas = [True] * num_minas + [False] * (filas_cols **2 - num_minas)
    random.shuffle(minas)
    return [minas[i:i+filas_cols] for i in range(0, len(minas), filas_cols)]

def imprimir_tablero():
    """
    Imprime el tablero, 
    lo convierte de matriz a algo entendible para el usuario
    """
    os.system("cls")
    print(" ", end="")
    for c in range(1, columnas + 1):
        print(f"{c:2} ", end="")
    print()

    for i in range(filas):
        print(chr(65 + i ), end=" ")
        for j in range(columnas):
            print(f"{tablero[i][j]:2} ", end="")
        print() 
    return

def generar_tablero():
    """
    Crea el tablero con las filas y columnas numeradas
    inicialmente pone todas las casillas con un punto
    """
    global tablero, reveladas
    tablero = [["." for _ in range(columnas)] for _ in range(filas)]
    reveladas = [[False for _ in range(columnas)] for _ in range(filas)] 

    return

def iniciar_partida():
    """
    Ajustamos todo para reiniciar una partida,
    en caso que haya terminado recien una
    """
    global minas, primer_movimiento

    primer_movimiento = True
    minas = generar_minas(filas_cols, num_minas)
    generar_tablero()
    partida()
    return


def buscar_coordenada(coord):
    """
    Valida que la coordenada exista
    """
    try:
        fila = ord(coord[0].upper()) - 65
        col = int(coord[1:]) - 1
        if 0 <= fila < filas and 0 <= col < columnas:
            return fila, col
        return None
    except:
        return None
    return


def esta_revelada(f, c):
    """
    Verifica si la coordenada ya ha sido revelada
    """
    return reveladas[f][c]

def es_mina(f, c):
    """
    Verifica si una coordenada corresponde a una mina
    """
    return minas[f][c]

def vecinos(f, c):
    """
    Recopila todos los vecinos de una casilla,
    verificando que no invente vecinos,
    osea que no vaya a crear casillas fuera del tablero
    (si la casilla esta en la orilla por ejemplo)
    """
    lista = []
    for df in [-1,0,1]:
        for dc in [-1,0,1]:
            nf, nc = f + df, c + dc
            if 0 <= nf < filas and 0 <= nc <columnas:
                if not (df == 0 and dc == 0):
                    lista.append((nf,nc))
    return lista

def contar_minas(f, c):
    """
    Cuenta el numero de minas alrededor de una casilla
    """
    return sum(1 for nf, nc in vecinos(f, c) if minas[nf][nc])

def desplazar_mina(f, c):
    """
    Si es el primer movimiento
    mueve la mina a otra casilla
    """
    for i in range(filas):
        for j in range(columnas):
            if not minas[i][j]:
                minas[i][j] = True
                minas[f][c] = False
                return


def mostrar_contenido(f, c):
    """
    Muestra el contenido de la casilla,
    si tiene minas cercanas solo el valor de cuantas minas hay,
    sino crea una reaccion en cadena.

    (Para el segundo caso)
    Podemos simular una pila para esta reaccion en cadena
    e ir añadiendo los vecinos hasta que no hayan más
    valores libres en el perímetro
    """
    pila = [(f, c)]
    
    while pila:
        x, y = pila.pop()
        if reveladas[x][y]:
            continue

        reveladas[x][y] = True
        cantidad = contar_minas(x, y)

        if cantidad == 0:
            tablero[x][y] = " "
            for nx, ny in vecinos(x, y):
                if not reveladas[nx][ny]:
                    pila.append((nx, ny))
        else:
            tablero[x][y] = str(cantidad)
    return

def mostrar_minas():
    """
    Muestra todas las minas de un tablero
    en caso de perder o terminar la partida
    """
    for i in range(filas):
        for j in range(columnas):
            if minas[i][j]:
                tablero[i][j] = "*"
    return


def revelar_coordenada(f, c):
    """
    Verifica si es una mina,
    si lo es, muestra todas las minas
    sino muestra el contenido de la coordenada
    """
    global primer_movimiento

    if primer_movimiento and minas[f][c]:
        desplazar_mina(f, c)

    primer_movimiento = False

    if minas[f][c]:
        mostrar_minas()
        imprimir_tablero()
        print("Lo siento. Perdiste !!")
        return False
    
    mostrar_contenido(f, c)
    return True


def pedir_coordenada():
    """
    Pide una coordenada válida: A1, B12, P16
    (una letra + números, sin espacios)
    """
    while True:
        coord = input("Ingresa coordenada válida (ej: A5): ").strip().upper()
        if (
            len(coord) < 2 or
            not coord[0].isalpha() or
            not coord[1:].isdigit()
        ):
            print("Coordenada Invalida")
            continue

        pos = buscar_coordenada(coord)
        if not pos:
            print("Coordenada Invalida")
            continue

        f, c = pos

        if esta_revelada(f, c):
            print("Esa casilla ya está revelada")
            continue
        return f, c


def victoria():
    for i in range(filas):
        for j in range(columnas):
            if not minas[i][j] and not reveladas[i][j]:
                return False
    return True

def partida():
    """
    Mantiene el juego hasta que pierda o gane
    """
    while True:
        imprimir_tablero()
        f, c = pedir_coordenada()

        if not revelar_coordenada(f, c):
            break
        
        if victoria():
            imprimir_tablero()
            print("Bien Hecho. Ganaste !!!")
            break
    op = input("¿Jugar otra vez? (s/n)").lower()
    if op == "s":
        iniciar_partida()
    else:
        os._exit(0)
    return

def menu():
    """
    Opciones de inicio
    """
    global filas_cols, num_minas, filas, columnas

    while True:
        os.system("cls")
        print("=== Buscaminas ===")
        print("1) Normal")
        print("2) Avanzado")
        print("3) Salir")

        op = input("Opcion: ")

        if op == "1":
            filas_cols = 9
            filas = columnas = filas_cols
            num_minas = 10
            iniciar_partida()
        elif op == "2":
            filas_cols = 16
            filas = columnas = filas_cols
            num_minas = 25
            iniciar_partida()
        elif op == "3":
            os._exit(0)
        else:
            print("Opcion Invalida")
            time.sleep(1)
    return
menu() #ejecución