#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de prueba para verificar la lógica del juego sin interfaz gráfica
"""

def verificar_ganador(tablero):
    """Verifica si hay un ganador en el tablero"""
    combinaciones = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Filas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columnas
        [0, 4, 8], [2, 4, 6]              # Diagonales
    ]
    
    for combo in combinaciones:
        if (tablero[combo[0]] == tablero[combo[1]] == 
            tablero[combo[2]] != ''):
            return True, tablero[combo[0]]
    
    return False, None

def buscar_movimiento_ganador(tablero, jugador):
    """Busca un movimiento que permita ganar o bloquear"""
    for i in range(9):
        if tablero[i] == '':
            tablero[i] = jugador
            ganador, _ = verificar_ganador(tablero)
            tablero[i] = ''
            if ganador:
                return i
    return None

def imprimir_tablero(tablero):
    """Imprime el tablero en consola"""
    print("\n")
    for i in range(0, 9, 3):
        fila = tablero[i:i+3]
        fila_str = [x if x != '' else str(i+j) for j, x in enumerate(fila)]
        print(f" {fila_str[0]} | {fila_str[1]} | {fila_str[2]} ")
        if i < 6:
            print("-----------")
    print("\n")

def test_logica_juego():
    """Prueba la lógica del juego"""
    print("=" * 50)
    print("PRUEBA DE LÓGICA DEL JUEGO DE TRES EN RAYA")
    print("=" * 50)
    
    # Test 1: Detectar victoria horizontal
    print("\n[TEST 1] Victoria horizontal:")
    tablero = ['X', 'X', 'X', '', '', '', '', '', '']
    imprimir_tablero(tablero)
    ganador, jugador = verificar_ganador(tablero)
    print(f"¿Hay ganador? {ganador}, Jugador: {jugador}")
    assert ganador == True and jugador == 'X', "Error en test 1"
    print("✓ Test 1 pasado")
    
    # Test 2: Detectar victoria vertical
    print("\n[TEST 2] Victoria vertical:")
    tablero = ['O', '', '', 'O', '', '', 'O', '', '']
    imprimir_tablero(tablero)
    ganador, jugador = verificar_ganador(tablero)
    print(f"¿Hay ganador? {ganador}, Jugador: {jugador}")
    assert ganador == True and jugador == 'O', "Error en test 2"
    print("✓ Test 2 pasado")
    
    # Test 3: Detectar victoria diagonal
    print("\n[TEST 3] Victoria diagonal:")
    tablero = ['X', '', '', '', 'X', '', '', '', 'X']
    imprimir_tablero(tablero)
    ganador, jugador = verificar_ganador(tablero)
    print(f"¿Hay ganador? {ganador}, Jugador: {jugador}")
    assert ganador == True and jugador == 'X', "Error en test 3"
    print("✓ Test 3 pasado")
    
    # Test 4: No hay ganador
    print("\n[TEST 4] Sin ganador:")
    tablero = ['X', 'O', 'X', '', '', '', '', '', '']
    imprimir_tablero(tablero)
    ganador, jugador = verificar_ganador(tablero)
    print(f"¿Hay ganador? {ganador}, Jugador: {jugador}")
    assert ganador == False, "Error en test 4"
    print("✓ Test 4 pasado")
    
    # Test 5: IA encuentra movimiento ganador
    print("\n[TEST 5] IA encuentra movimiento ganador:")
    tablero = ['O', 'O', '', '', '', '', '', '', '']
    imprimir_tablero(tablero)
    movimiento = buscar_movimiento_ganador(tablero, 'O')
    print(f"Mejor movimiento para O: posición {movimiento}")
    assert movimiento == 2, "Error en test 5"
    print("✓ Test 5 pasado")
    
    # Test 6: IA bloquea al jugador
    print("\n[TEST 6] IA bloquea al jugador:")
    tablero = ['X', 'X', '', '', '', '', '', '', '']
    imprimir_tablero(tablero)
    movimiento = buscar_movimiento_ganador(tablero, 'X')
    print(f"Movimiento para bloquear X: posición {movimiento}")
    assert movimiento == 2, "Error en test 6"
    print("✓ Test 6 pasado")
    
    # Test 7: Empate
    print("\n[TEST 7] Empate:")
    tablero = ['X', 'O', 'X', 'X', 'O', 'O', 'O', 'X', 'X']
    imprimir_tablero(tablero)
    ganador, jugador = verificar_ganador(tablero)
    empate = '' not in tablero and not ganador
    print(f"¿Es empate? {empate}")
    assert empate == True, "Error en test 7"
    print("✓ Test 7 pasado")
    
    print("\n" + "=" * 50)
    print("✓ TODOS LOS TESTS PASADOS CORRECTAMENTE")
    print("=" * 50)
    print("\nLa lógica del juego funciona correctamente.")
    print("Para jugar, ejecuta: python3 tres_en_raya.py")
    print("\nNota: Necesitas tener Tkinter instalado para la interfaz gráfica.")

if __name__ == "__main__":
    test_logica_juego()

# Made with Bob
