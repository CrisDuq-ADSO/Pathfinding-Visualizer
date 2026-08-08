"""
renderer.py
-----------
Convierte el estado del modelo (Grid) en dibujo real usando turtle.
Mantiene la lógica de "qué color va en cada celda" separada del
modelo de datos y de la lógica de los algoritmos.
"""

import turtle

from . import config


def cell_to_pixel(col, row):
    """Esquina superior izquierda de la celda, en coordenadas de turtle."""
    x = config.GRID_LEFT_X + col * config.CELL_SIZE
    y = config.GRID_TOP_Y - row * config.CELL_SIZE
    return x, y


def pixel_to_cell(x, y):
    """Convierte una posición de click en coordenadas de columna/fila."""
    col = int((x - config.GRID_LEFT_X) // config.CELL_SIZE)
    row = int((config.GRID_TOP_Y - y) // config.CELL_SIZE)
    return col, row


def cell_color(grid, node):
    """Determina el color de una celda según su tipo y estado de búsqueda."""
    cell_type = grid.cell_type.get(node, "empty")

    if cell_type == "wall":
        return config.WALL_COLOR
    if cell_type == "start":
        return config.START_COLOR
    if cell_type == "end":
        return config.END_COLOR

    state = grid.search_state.get(node)
    if state == "path":
        return config.PATH_COLOR
    if state == "visited":
        return config.VISITED_COLOR
    if state == "frontier":
        return config.FRONTIER_COLOR

    if cell_type == "terrain":
        return config.TERRAIN_COLOR
    return config.EMPTY_COLOR


class Renderer:
    def __init__(self):
        self.painter = turtle.Turtle()
        self.painter.hideturtle()
        self.painter.penup()
        self.painter.speed(0)

    def draw_cell(self, grid, node):
        col, row = node
        x, y = cell_to_pixel(col, row)
        color = cell_color(grid, node)

        self.painter.goto(x, y)
        self.painter.setheading(0)
        self.painter.pencolor(config.GRID_LINE_COLOR)
        self.painter.fillcolor(color)
        self.painter.pendown()
        self.painter.begin_fill()
        for _ in range(4):
            self.painter.forward(config.CELL_SIZE)
            self.painter.right(90)
        self.painter.end_fill()
        self.painter.penup()

    def draw_grid(self, grid):
        for node in grid.cell_type:
            self.draw_cell(grid, node)
