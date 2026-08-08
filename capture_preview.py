"""
capture_preview.py
-------------------
Script auxiliar (no forma parte del programa principal) que arma un
laberinto de demostración, ejecuta A* sobre él y toma una captura de
pantalla para usarla como vista previa en el README.
"""

import os
import random
import subprocess
import time
import turtle

from src import algorithms, config
from src.grid import Grid
from src.renderer import Renderer

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "assets", "preview.png")


def build_demo_scene():
    screen = turtle.Screen()
    screen.setup(width=config.SCREEN_WIDTH, height=config.SCREEN_HEIGHT)
    screen.bgcolor(config.BG_COLOR)
    screen.title(config.TITLE)
    screen.tracer(0)

    grid = Grid(config.GRID_COLS, config.GRID_ROWS)
    renderer = Renderer()

    random.seed(11)
    grid.randomize_walls(density=0.24)

    start = (1, 1)
    end = (config.GRID_COLS - 2, config.GRID_ROWS - 2)
    grid.cell_type[start] = "empty"
    grid.cell_type[end] = "empty"
    grid.set_start(start)
    grid.set_end(end)

    for _ in range(22):
        c = random.randint(0, config.GRID_COLS - 1)
        r = random.randint(0, config.GRID_ROWS - 1)
        grid.toggle_terrain((c, r))

    renderer.draw_grid(grid)
    screen.update()

    def on_step(node, kind):
        if node in (grid.start, grid.end):
            return
        grid.search_state[node] = kind
        renderer.draw_cell(grid, node)

    path, visited_count = algorithms.astar(grid, grid.start, grid.end, on_step)
    for node in path:
        if node in (grid.start, grid.end):
            continue
        grid.search_state[node] = "path"
        renderer.draw_cell(grid, node)
    screen.update()

    hud = turtle.Turtle()
    hud.hideturtle()
    hud.penup()
    half_h = config.SCREEN_HEIGHT / 2

    hud.goto(0, half_h - 40)
    hud.color(config.TEXT_COLOR)
    hud.write(config.TITLE, align="center", font=("Courier New", 20, "bold"))

    hud.goto(0, half_h - 75)
    hud.color(config.ACCENT_COLOR)
    hud.write(
        "Click: inicio -> fin -> muros   |   Click derecho: terreno con costo   |   M: laberinto aleatorio",
        align="center", font=("Courier New", 11, "normal"),
    )
    hud.goto(0, half_h - 105)
    hud.write(
        "1: BFS   2: DFS   3: Dijkstra   4: A*   |   R: limpiar busqueda   C: limpiar todo",
        align="center", font=("Courier New", 11, "normal"),
    )

    hud.goto(0, -half_h + 30)
    hud.color(config.TEXT_COLOR)
    label = "A* (A-estrella)"
    hud.write(
        f"{label} -> nodos visitados: {visited_count}   longitud del camino: {len(path)}",
        align="center", font=("Courier New", 12, "bold"),
    )

    screen.update()
    return screen


if __name__ == "__main__":
    screen = build_demo_scene()
    time.sleep(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    subprocess.run(["import", "-window", "root", OUTPUT_PATH], check=True)
    turtle.bye()
