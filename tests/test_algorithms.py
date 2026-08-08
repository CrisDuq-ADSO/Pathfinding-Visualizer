"""
Pruebas mínimas de los algoritmos, sin turtle, para validar la lógica
antes de conectarla a la interfaz gráfica.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.grid import Grid
from src import algorithms


def make_test_grid():
    grid = Grid(10, 10)
    # Pared vertical con un hueco, para forzar un desvío real
    for r in range(10):
        if r != 5:
            grid.cell_type[(5, r)] = "wall"
    grid.set_start((0, 0))
    grid.set_end((9, 9))
    return grid


def test_all_algorithms_find_same_or_valid_path():
    grid = make_test_grid()
    results = {}
    for key, (name, fn) in algorithms.ALGORITHMS.items():
        path, visited = fn(grid, grid.start, grid.end)
        assert path, f"{name} no encontró camino (debería existir uno)"
        assert path[0] == grid.start
        assert path[-1] == grid.end
        # Cada paso del camino debe ser un vecino válido del anterior
        for a, b in zip(path, path[1:]):
            assert b in grid.get_neighbors(a), f"{name}: paso inválido {a}->{b}"
        results[key] = (name, len(path), visited)
        print(f"OK {name}: longitud={len(path)} visitados={visited}")

    # BFS y A* deben encontrar el camino más corto en distancia (sin pesos)
    bfs_len = results["1"][1]
    astar_len = results["4"][1]
    assert bfs_len == astar_len, "BFS y A* deberían dar el mismo largo sin terreno con costo"
    print("OK: BFS y A* coinciden en longitud de camino óptimo")


def test_no_path_when_fully_blocked():
    grid = Grid(5, 5)
    for r in range(5):
        grid.cell_type[(2, r)] = "wall"
    grid.set_start((0, 0))
    grid.set_end((4, 4))
    path, visited = algorithms.bfs(grid, grid.start, grid.end)
    assert path == [], "No debería existir camino con una pared completa"
    print(f"OK: sin camino detectado correctamente ({visited} nodos visitados)")


def test_dijkstra_respects_terrain_cost():
    grid = Grid(5, 1)
    grid.set_start((0, 0))
    grid.set_end((4, 0))
    grid.cell_type[(2, 0)] = "terrain"
    path, visited = algorithms.dijkstra(grid, grid.start, grid.end)
    assert path == [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)]
    print("OK: Dijkstra atraviesa el terreno cuando es la única vía")


if __name__ == "__main__":
    test_all_algorithms_find_same_or_valid_path()
    test_no_path_when_fully_blocked()
    test_dijkstra_respects_terrain_cost()
    print("\nTodas las pruebas pasaron correctamente.")
