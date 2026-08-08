"""
grid.py
-------
Modelo de datos de la cuadrícula: qué tipo de celda es cada casilla
(vacía, muro, terreno con costo, inicio, fin) y el estado visual de
búsqueda (visitada, en frontera, parte del camino final).

Esta clase no dibuja nada — solo mantiene el estado. El dibujo vive
en renderer.py, siguiendo el principio de separar datos de presentación.
"""

import random

from . import config


class Grid:
    def __init__(self, cols, rows):
        self.cols = cols
        self.rows = rows
        self.cell_type = {}
        self.search_state = {}
        self.start = None
        self.end = None
        self.reset_full()

    def reset_full(self):
        """Limpia absolutamente todo: muros, terreno, inicio, fin y búsqueda."""
        self.cell_type = {
            (c, r): "empty" for c in range(self.cols) for r in range(self.rows)
        }
        self.search_state = {
            (c, r): None for c in range(self.cols) for r in range(self.rows)
        }
        self.start = None
        self.end = None

    def reset_search(self):
        """Limpia solo la visualización de búsqueda (mantiene el laberinto)."""
        for key in self.search_state:
            self.search_state[key] = None

    def in_bounds(self, node):
        c, r = node
        return 0 <= c < self.cols and 0 <= r < self.rows

    def is_walkable(self, node):
        return self.cell_type.get(node) != "wall"

    def get_neighbors(self, node):
        """Vecinos ortogonales (4 direcciones) transitables dentro del tablero."""
        c, r = node
        candidates = [(c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)]
        return [n for n in candidates if self.in_bounds(n) and self.is_walkable(n)]

    def get_cost(self, node):
        """Costo de entrar a una celda: mayor en terreno difícil."""
        return config.TERRAIN_COST if self.cell_type.get(node) == "terrain" else 1

    def set_start(self, node):
        if self.start is not None:
            self.cell_type[self.start] = "empty"
        self.cell_type[node] = "start"
        self.start = node

    def set_end(self, node):
        if self.end is not None:
            self.cell_type[self.end] = "empty"
        self.cell_type[node] = "end"
        self.end = node

    def toggle_wall(self, node):
        if node in (self.start, self.end):
            return
        current = self.cell_type.get(node)
        self.cell_type[node] = "empty" if current == "wall" else "wall"

    def toggle_terrain(self, node):
        if node in (self.start, self.end) or self.cell_type.get(node) == "wall":
            return
        current = self.cell_type.get(node)
        self.cell_type[node] = "empty" if current == "terrain" else "terrain"

    def randomize_walls(self, density=None):
        """Genera un laberinto aleatorio, respetando inicio y fin si existen."""
        density = config.MAZE_DENSITY if density is None else density
        for node in self.cell_type:
            if node in (self.start, self.end):
                continue
            self.cell_type[node] = "wall" if random.random() < density else "empty"
        self.reset_search()
