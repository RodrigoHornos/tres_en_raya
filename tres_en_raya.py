#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Juego de Tres en Raya (Tic-Tac-Toe)
Soporta modo de 1 jugador (vs IA) y 2 jugadores
"""

import tkinter as tk
from tkinter import messagebox
import random
from typing import Optional, List, Tuple


class TresEnRaya:
    """Clase principal del juego de Tres en Raya"""
    
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Tres en Raya")
        self.ventana.resizable(False, False)
        
        # Variables del juego
        self.tablero = ['' for _ in range(9)]
        self.jugador_actual = 'X'
        self.modo_juego = None  # 1 para un jugador, 2 para dos jugadores
        self.juego_activo = False
        
        # Colores
        self.color_fondo = '#2C3E50'
        self.color_boton = '#34495E'
        self.color_x = '#E74C3C'
        self.color_o = '#3498DB'
        self.color_texto = '#ECF0F1'
        
        self.ventana.configure(bg=self.color_fondo)
        
        # Crear interfaz
        self.crear_menu_inicial()
        
    def crear_menu_inicial(self):
        """Crea el menú inicial para seleccionar modo de juego"""
        # Limpiar ventana
        for widget in self.ventana.winfo_children():
            widget.destroy()
        
        # Frame principal
        frame_menu = tk.Frame(self.ventana, bg=self.color_fondo, padx=40, pady=40)
        frame_menu.pack()
        
        # Título
        titulo = tk.Label(
            frame_menu,
            text="TRES EN RAYA",
            font=('Arial', 32, 'bold'),
            bg=self.color_fondo,
            fg=self.color_texto
        )
        titulo.pack(pady=20)
        
        # Subtítulo
        subtitulo = tk.Label(
            frame_menu,
            text="Selecciona el modo de juego",
            font=('Arial', 14),
            bg=self.color_fondo,
            fg=self.color_texto
        )
        subtitulo.pack(pady=10)
        
        # Botón 1 jugador
        btn_1_jugador = tk.Button(
            frame_menu,
            text="🤖 1 Jugador (vs IA)",
            font=('Arial', 16, 'bold'),
            bg=self.color_boton,
            fg=self.color_texto,
            activebackground='#4A5F7F',
            activeforeground=self.color_texto,
            width=20,
            height=2,
            command=lambda: self.iniciar_juego(1),
            cursor='hand2'
        )
        btn_1_jugador.pack(pady=10)
        
        # Botón 2 jugadores
        btn_2_jugadores = tk.Button(
            frame_menu,
            text="👥 2 Jugadores",
            font=('Arial', 16, 'bold'),
            bg=self.color_boton,
            fg=self.color_texto,
            activebackground='#4A5F7F',
            activeforeground=self.color_texto,
            width=20,
            height=2,
            command=lambda: self.iniciar_juego(2),
            cursor='hand2'
        )
        btn_2_jugadores.pack(pady=10)
        
    def iniciar_juego(self, modo: int):
        """Inicia el juego con el modo seleccionado"""
        self.modo_juego = modo
        self.tablero = ['' for _ in range(9)]
        self.jugador_actual = 'X'
        self.juego_activo = True
        self.crear_tablero()
        
    def crear_tablero(self):
        """Crea la interfaz del tablero de juego"""
        # Limpiar ventana
        for widget in self.ventana.winfo_children():
            widget.destroy()
        
        # Frame principal
        frame_principal = tk.Frame(self.ventana, bg=self.color_fondo, padx=20, pady=20)
        frame_principal.pack()
        
        # Título con turno actual
        self.label_turno = tk.Label(
            frame_principal,
            text=self.obtener_texto_turno(),
            font=('Arial', 18, 'bold'),
            bg=self.color_fondo,
            fg=self.color_texto
        )
        self.label_turno.pack(pady=10)
        
        # Frame del tablero
        frame_tablero = tk.Frame(frame_principal, bg=self.color_fondo)
        frame_tablero.pack(pady=10)
        
        # Crear botones del tablero (3x3)
        self.botones = []
        for i in range(9):
            fila = i // 3
            columna = i % 3
            
            boton = tk.Button(
                frame_tablero,
                text='',
                font=('Arial', 36, 'bold'),
                width=5,
                height=2,
                bg=self.color_boton,
                fg=self.color_texto,
                activebackground='#4A5F7F',
                command=lambda pos=i: self.hacer_movimiento(pos),
                cursor='hand2'
            )
            boton.grid(row=fila, column=columna, padx=5, pady=5)
            self.botones.append(boton)
        
        # Frame de botones de control
        frame_controles = tk.Frame(frame_principal, bg=self.color_fondo)
        frame_controles.pack(pady=10)
        
        # Botón reiniciar
        btn_reiniciar = tk.Button(
            frame_controles,
            text="🔄 Reiniciar",
            font=('Arial', 12, 'bold'),
            bg=self.color_boton,
            fg=self.color_texto,
            activebackground='#4A5F7F',
            command=lambda: self.iniciar_juego(self.modo_juego) if self.modo_juego else None,
            cursor='hand2'
        )
        btn_reiniciar.pack(side=tk.LEFT, padx=5)
        
        # Botón menú
        btn_menu = tk.Button(
            frame_controles,
            text="🏠 Menú",
            font=('Arial', 12, 'bold'),
            bg=self.color_boton,
            fg=self.color_texto,
            activebackground='#4A5F7F',
            command=self.crear_menu_inicial,
            cursor='hand2'
        )
        btn_menu.pack(side=tk.LEFT, padx=5)
        
    def obtener_texto_turno(self) -> str:
        """Obtiene el texto del turno actual"""
        if self.modo_juego == 1:
            if self.jugador_actual == 'X':
                return "Tu turno (X)"
            else:
                return "Turno de la IA (O)"
        else:
            return f"Turno del Jugador {self.jugador_actual}"
    
    def hacer_movimiento(self, posicion: int):
        """Realiza un movimiento en la posición especificada"""
        if not self.juego_activo or self.tablero[posicion] != '':
            return
        
        # Realizar movimiento
        self.tablero[posicion] = self.jugador_actual
        self.actualizar_boton(posicion)
        
        # Verificar si hay ganador
        if self.verificar_ganador():
            self.juego_activo = False
            self.mostrar_resultado(f"¡Jugador {self.jugador_actual} gana!")
            return
        
        # Verificar empate
        if '' not in self.tablero:
            self.juego_activo = False
            self.mostrar_resultado("¡Empate!")
            return
        
        # Cambiar turno
        self.jugador_actual = 'O' if self.jugador_actual == 'X' else 'X'
        self.label_turno.config(text=self.obtener_texto_turno())
        
        # Si es modo 1 jugador y es turno de la IA
        if self.modo_juego == 1 and self.jugador_actual == 'O':
            self.ventana.after(500, self.movimiento_ia)
    
    def actualizar_boton(self, posicion: int):
        """Actualiza el botón con el símbolo del jugador"""
        simbolo = self.tablero[posicion]
        color = self.color_x if simbolo == 'X' else self.color_o
        self.botones[posicion].config(text=simbolo, fg=color, state='disabled')
    
    def movimiento_ia(self):
        """Realiza el movimiento de la IA"""
        if not self.juego_activo:
            return
        
        # Estrategia de la IA: minimax simplificado
        mejor_movimiento = self.obtener_mejor_movimiento()
        
        if mejor_movimiento is not None:
            self.hacer_movimiento(mejor_movimiento)
    
    def obtener_mejor_movimiento(self) -> Optional[int]:
        """Obtiene el mejor movimiento para la IA usando estrategia inteligente"""
        # 1. Intentar ganar
        movimiento = self.buscar_movimiento_ganador('O')
        if movimiento is not None:
            return movimiento
        
        # 2. Bloquear al jugador
        movimiento = self.buscar_movimiento_ganador('X')
        if movimiento is not None:
            return movimiento
        
        # 3. Tomar el centro si está disponible
        if self.tablero[4] == '':
            return 4
        
        # 4. Tomar una esquina disponible
        esquinas = [0, 2, 6, 8]
        esquinas_disponibles = [i for i in esquinas if self.tablero[i] == '']
        if esquinas_disponibles:
            return random.choice(esquinas_disponibles)
        
        # 5. Tomar cualquier posición disponible
        posiciones_disponibles = [i for i in range(9) if self.tablero[i] == '']
        if posiciones_disponibles:
            return random.choice(posiciones_disponibles)
        
        return None
    
    def buscar_movimiento_ganador(self, jugador: str) -> Optional[int]:
        """Busca un movimiento que permita ganar o bloquear"""
        for i in range(9):
            if self.tablero[i] == '':
                # Probar movimiento
                self.tablero[i] = jugador
                if self.verificar_ganador():
                    self.tablero[i] = ''
                    return i
                self.tablero[i] = ''
        return None
    
    def verificar_ganador(self) -> bool:
        """Verifica si hay un ganador"""
        # Combinaciones ganadoras
        combinaciones = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Filas
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columnas
            [0, 4, 8], [2, 4, 6]              # Diagonales
        ]
        
        for combo in combinaciones:
            if (self.tablero[combo[0]] == self.tablero[combo[1]] == 
                self.tablero[combo[2]] != ''):
                # Resaltar combinación ganadora
                for pos in combo:
                    self.botones[pos].config(bg='#27AE60')
                return True
        
        return False
    
    def mostrar_resultado(self, mensaje: str):
        """Muestra el resultado del juego"""
        self.label_turno.config(text=mensaje)
        
        # Deshabilitar todos los botones
        for boton in self.botones:
            boton.config(state='disabled')
        
        # Mostrar mensaje
        self.ventana.after(100, lambda: messagebox.showinfo("Fin del juego", mensaje))
    
    def ejecutar(self):
        """Ejecuta el juego"""
        self.ventana.mainloop()


def main():
    """Función principal"""
    juego = TresEnRaya()
    juego.ejecutar()


if __name__ == "__main__":
    main()

# Made with Bob
