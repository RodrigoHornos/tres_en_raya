# Tres en Raya (Tic-Tac-Toe)

Un juego clásico de tres en raya implementado en Python con interfaz gráfica usando Tkinter.

## Características

- 🎮 **Dos modos de juego:**
  - 1 Jugador: Juega contra una IA inteligente
  - 2 Jugadores: Juega con un amigo en el mismo ordenador

- 🤖 **IA Inteligente:**
  - Intenta ganar cuando puede
  - Bloquea tus movimientos ganadores
  - Usa estrategias óptimas (centro, esquinas)

- 🎨 **Interfaz atractiva:**
  - Diseño moderno con colores agradables
  - Botones grandes y fáciles de usar
  - Indicador de turno actual
  - Resaltado de combinación ganadora

## Requisitos

- Python 3.6 o superior
- Tkinter (incluido por defecto en la mayoría de instalaciones de Python)

## Instalación

1. Clona o descarga este repositorio
2. Asegúrate de tener Python instalado

## Uso

Ejecuta el juego con:

```bash
python tres_en_raya.py
```

O en sistemas Unix/Linux:

```bash
python3 tres_en_raya.py
```

También puedes hacer el archivo ejecutable:

```bash
chmod +x tres_en_raya.py
./tres_en_raya.py
```

## Cómo jugar

1. **Selecciona el modo de juego:**
   - Haz clic en "1 Jugador (vs IA)" para jugar contra la computadora
   - Haz clic en "2 Jugadores" para jugar con otra persona

2. **Realiza tu movimiento:**
   - Haz clic en cualquier casilla vacía del tablero
   - El jugador X siempre comienza primero

3. **Gana el juego:**
   - Consigue tres símbolos iguales en línea (horizontal, vertical o diagonal)
   - Si todas las casillas se llenan sin ganador, es empate

4. **Controles:**
   - **Reiniciar:** Comienza una nueva partida con el mismo modo
   - **Menú:** Vuelve al menú principal para cambiar de modo

## Reglas

- El jugador X siempre comienza
- Los jugadores se turnan para colocar su símbolo (X u O)
- El primer jugador en conseguir tres símbolos en línea gana
- Si el tablero se llena sin ganador, el juego termina en empate

## Estrategia de la IA

La IA usa las siguientes estrategias en orden de prioridad:

1. **Ganar:** Si puede ganar en el siguiente movimiento, lo hace
2. **Bloquear:** Si el jugador puede ganar, lo bloquea
3. **Centro:** Intenta tomar el centro si está disponible
4. **Esquinas:** Prefiere las esquinas sobre los lados
5. **Cualquier posición:** Toma cualquier casilla disponible

## Capturas de pantalla

El juego incluye:
- Menú inicial con selección de modo
- Tablero de juego 3x3 interactivo
- Indicador de turno actual
- Resaltado de combinación ganadora
- Botones de control (Reiniciar y Menú)

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y personal.

## Autor

Desarrollado como ejemplo de juego en Python con Tkinter.