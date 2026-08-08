"""
controller.py
-------------
Capa de interacción: escucha clics y teclas, actualiza el modelo
(Grid), pide al Renderer que dibuje los cambios, y ejecuta los
algoritmos de búsqueda mostrando estadísticas en pantalla (HUD).
"""

import time
import turtle

from . import algorithms
from . import config
from .grid import Grid
from .renderer import Renderer, pixel_to_cell


class Controller:
    def __init__(self, screen):
        self.screen = screen
        self.grid = Grid(config.GRID_COLS, config.GRID_ROWS)
        self.renderer = Renderer()
        self.hud = turtle.Turtle()
        self.hud.hideturtle()
        self.hud.penup()
        self.running = False

        self.renderer.draw_grid(self.grid)
        self.draw_hud()
        self.screen.update()

        self.screen.onclick(self.handle_left_click, btn=1)
        self.screen.onclick(self.handle_right_click, btn=3)
        for key in algorithms.ALGORITHMS:
            self.screen.onkey(self._make_runner(key), key)
        self.screen.onkey(self.clear_all, "c")
        self.screen.onkey(self.clear_search, "r")
        self.screen.onkey(self.randomize, "m")
        self.screen.listen()

    # ------------------------------------------------------------------
    # HUD (título, instrucciones, estadísticas)
    # ------------------------------------------------------------------
    def draw_hud(self, message=None):
        self.hud.clear()
        half_h = config.SCREEN_HEIGHT / 2

        self.hud.goto(0, half_h - 40)
        self.hud.color(config.TEXT_COLOR)
        self.hud.write(config.TITLE, align="center", font=("Courier New", 20, "bold"))

        self.hud.goto(0, half_h - 75)
        self.hud.color(config.ACCENT_COLOR)
        self.hud.write(
            "Click: inicio -> fin -> muros   |   Click derecho: terreno con costo   |   M: laberinto aleatorio",
            align="center", font=("Courier New", 11, "normal"),
        )

        self.hud.goto(0, half_h - 105)
        self.hud.write(
            "1: BFS   2: DFS   3: Dijkstra   4: A*   |   R: limpiar busqueda   C: limpiar todo",
            align="center", font=("Courier New", 11, "normal"),
        )

        self.hud.goto(0, -half_h + 30)
        self.hud.color(config.TEXT_COLOR)
        self.hud.write(
            message or "Haz click en el tablero para colocar el punto de inicio.",
            align="center", font=("Courier New", 12, "bold"),
        )

    # ------------------------------------------------------------------
    # Entrada de mouse
    # ------------------------------------------------------------------
    def handle_left_click(self, x, y):
        if self.running:
            return
        node = pixel_to_cell(x, y)
        if not self.grid.in_bounds(node):
            return

        if self.grid.start is None:
            self.grid.set_start(node)
            self.draw_hud("Ahora coloca el punto final.")
        elif self.grid.end is None:
            if node == self.grid.start:
                return
            self.grid.set_end(node)
            self.draw_hud("Agrega muros con click. Presiona 1-4 para ejecutar un algoritmo.")
        else:
            self.grid.toggle_wall(node)

        self.renderer.draw_cell(self.grid, node)
        self.screen.update()

    def handle_right_click(self, x, y):
        if self.running:
            return
        node = pixel_to_cell(x, y)
        if not self.grid.in_bounds(node):
            return
        self.grid.toggle_terrain(node)
        self.renderer.draw_cell(self.grid, node)
        self.screen.update()

    # ------------------------------------------------------------------
    # Ejecución de algoritmos
    # ------------------------------------------------------------------
    def _make_runner(self, key):
        def runner():
            self.run_algorithm(key)
        return runner

    def run_algorithm(self, key):
        if self.running:
            return
        if self.grid.start is None or self.grid.end is None:
            self.draw_hud("Falta colocar el inicio y/o el final antes de ejecutar.")
            self.screen.update()
            return

        self.running = True
        self.grid.reset_search()
        self.renderer.draw_grid(self.grid)

        name, algo_fn = algorithms.ALGORITHMS[key]
        self.draw_hud(f"Ejecutando {name}...")
        self.screen.update()

        visited_steps = {"count": 0}

        def on_step(node, kind):
            if node in (self.grid.start, self.grid.end):
                return
            self.grid.search_state[node] = kind
            self.renderer.draw_cell(self.grid, node)
            if kind == "visit":
                visited_steps["count"] += 1
                if visited_steps["count"] % config.STEPS_PER_FRAME == 0:
                    self.screen.update()
                    time.sleep(config.ANIMATION_DELAY)

        start_time = time.time()
        path, visited_count = algo_fn(self.grid, self.grid.start, self.grid.end, on_step)
        elapsed_ms = (time.time() - start_time) * 1000

        for node in path:
            if node in (self.grid.start, self.grid.end):
                continue
            self.grid.search_state[node] = "path"
            self.renderer.draw_cell(self.grid, node)
        self.screen.update()

        if path:
            msg = (f"{name} -> nodos visitados: {visited_count}   "
                   f"longitud del camino: {len(path)}   tiempo: {elapsed_ms:.1f} ms")
        else:
            msg = f"{name} -> no existe un camino posible ({visited_count} nodos visitados)."

        self.draw_hud(msg)
        self.screen.update()
        self.running = False

    # ------------------------------------------------------------------
    # Controles generales
    # ------------------------------------------------------------------
    def clear_all(self):
        if self.running:
            return
        self.grid.reset_full()
        self.renderer.draw_grid(self.grid)
        self.draw_hud("Tablero limpio. Coloca el punto de inicio.")
        self.screen.update()

    def clear_search(self):
        if self.running:
            return
        self.grid.reset_search()
        self.renderer.draw_grid(self.grid)
        self.draw_hud("Busqueda limpiada. El laberinto se mantiene.")
        self.screen.update()

    def randomize(self):
        if self.running:
            return
        self.grid.randomize_walls()
        self.renderer.draw_grid(self.grid)
        self.draw_hud("Laberinto generado. Coloca inicio y fin si hace falta.")
        self.screen.update()
