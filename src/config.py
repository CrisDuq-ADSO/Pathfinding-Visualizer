"""
config.py
---------
Configuración centralizada del visualizador: dimensiones, colores
(paleta estilo editor de código oscuro), costos y velocidad de
animación. Cambiar valores aquí ajusta todo el proyecto.
"""

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 760
BG_COLOR = "#0d1117"

TITLE = "Visualizador de Algoritmos de Pathfinding"

# --- Cuadrícula ---
GRID_COLS = 30
GRID_ROWS = 18
CELL_SIZE = 26

GRID_LEFT_X = -(GRID_COLS * CELL_SIZE) / 2
GRID_TOP_Y = 210

# --- Paleta (inspirada en editores de código oscuros) ---
GRID_LINE_COLOR = "#30363d"
EMPTY_COLOR = "#161b22"
WALL_COLOR = "#484f58"
TERRAIN_COLOR = "#9e6a03"     # celda con costo extra ("terreno difícil")
START_COLOR = "#3fb950"
END_COLOR = "#f85149"
FRONTIER_COLOR = "#388bfd"    # nodos en cola, pendientes de explorar
VISITED_COLOR = "#163b6e"     # nodos ya explorados
PATH_COLOR = "#d29922"        # camino final encontrado
TEXT_COLOR = "#c9d1d9"
ACCENT_COLOR = "#58a6ff"

# --- Costos y generación ---
TERRAIN_COST = 5
MAZE_DENSITY = 0.28

# --- Animación ---
ANIMATION_DELAY = 0.01
STEPS_PER_FRAME = 2
