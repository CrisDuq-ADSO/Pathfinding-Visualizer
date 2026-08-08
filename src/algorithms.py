"""
algorithms.py
-------------
Implementación de cuatro algoritmos clásicos de búsqueda de caminos
sobre un grafo implícito (la cuadrícula). Cada función recibe un
callback `on_step(nodo, tipo)` que se invoca durante la ejecución,
lo que permite animar la búsqueda en tiempo real sin acoplar el
algoritmo a turtle ni a ninguna librería gráfica.

Complejidad (V = celdas, E = conexiones):
    BFS       -> O(V + E), garantiza el camino más corto sin pesos
    DFS       -> O(V + E), NO garantiza el camino más corto
    Dijkstra  -> O((V + E) log V), camino óptimo con pesos
    A*        -> O((V + E) log V), como Dijkstra pero guiado por
                 heurística (distancia Manhattan), explora menos nodos
"""

import heapq
import itertools
from collections import deque


def reconstruct_path(came_from, start, end):
    """Reconstruye el camino desde 'end' hasta 'start' usando el mapa came_from."""
    if end not in came_from:
        return []
    path = []
    current = end
    while current != start:
        path.append(current)
        current = came_from[current]
    path.append(start)
    path.reverse()
    return path


def bfs(grid, start, end, on_step=None):
    """Búsqueda en anchura: explora nivel por nivel usando una cola FIFO."""
    frontier = deque([start])
    came_from = {start: None}
    visited_count = 0

    while frontier:
        current = frontier.popleft()
        visited_count += 1
        if on_step:
            on_step(current, "visit")
        if current == end:
            break
        for neighbor in grid.get_neighbors(current):
            if neighbor not in came_from:
                came_from[neighbor] = current
                frontier.append(neighbor)
                if on_step:
                    on_step(neighbor, "frontier")

    return reconstruct_path(came_from, start, end), visited_count


def dfs(grid, start, end, on_step=None):
    """Búsqueda en profundidad: explora usando una pila (LIFO), sin garantía de óptimo."""
    frontier = [start]
    came_from = {start: None}
    visited_set = {start}
    visited_count = 0

    while frontier:
        current = frontier.pop()
        visited_count += 1
        if on_step:
            on_step(current, "visit")
        if current == end:
            break
        for neighbor in grid.get_neighbors(current):
            if neighbor not in visited_set:
                visited_set.add(neighbor)
                came_from[neighbor] = current
                frontier.append(neighbor)
                if on_step:
                    on_step(neighbor, "frontier")

    return reconstruct_path(came_from, start, end), visited_count


def dijkstra(grid, start, end, on_step=None):
    """Camino más corto respetando el costo de cada celda (cola de prioridad)."""
    counter = itertools.count()
    frontier = [(0, next(counter), start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    closed = set()
    visited_count = 0

    while frontier:
        cost, _, current = heapq.heappop(frontier)
        if current in closed:
            continue
        closed.add(current)
        visited_count += 1
        if on_step:
            on_step(current, "visit")
        if current == end:
            break
        for neighbor in grid.get_neighbors(current):
            new_cost = cost_so_far[current] + grid.get_cost(neighbor)
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                heapq.heappush(frontier, (new_cost, next(counter), neighbor))
                if on_step:
                    on_step(neighbor, "frontier")

    return reconstruct_path(came_from, start, end), visited_count


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, end, on_step=None):
    """Como Dijkstra, pero prioriza nodos cercanos al destino (heurística admisible)."""
    counter = itertools.count()
    frontier = [(0, next(counter), start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    closed = set()
    visited_count = 0

    while frontier:
        _, _, current = heapq.heappop(frontier)
        if current in closed:
            continue
        closed.add(current)
        visited_count += 1
        if on_step:
            on_step(current, "visit")
        if current == end:
            break
        for neighbor in grid.get_neighbors(current):
            new_cost = cost_so_far[current] + grid.get_cost(neighbor)
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + manhattan(neighbor, end)
                came_from[neighbor] = current
                heapq.heappush(frontier, (priority, next(counter), neighbor))
                if on_step:
                    on_step(neighbor, "frontier")

    return reconstruct_path(came_from, start, end), visited_count


ALGORITHMS = {
    "1": ("BFS (Busqueda en anchura)", bfs),
    "2": ("DFS (Busqueda en profundidad)", dfs),
    "3": ("Dijkstra", dijkstra),
    "4": ("A* (A-estrella)", astar),
}
