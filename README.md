# ♨️ Pathfinding Visualizer — BFS, DFS, Dijkstra & A*

Visualizador interactivo de algoritmos de búsqueda de caminos, construido en Python puro (sin frameworks) con la librería estándar `turtle`. Dibuja una cuadrícula donde puedes colocar muros y terreno con costo, y observar en tiempo real cómo cuatro algoritmos distintos exploran el espacio para encontrar el camino óptimo o no encontrarlo.

![Vista previa](assets/preview.png)

## 🎯 Por qué este proyecto

El pathfinding no es un ejercicio académico: es el corazón de sistemas de navegación GPS, motores de IA en videojuegos, planificación de rutas en robótica y optimización logística. Este proyecto implementa y compara cuatro enfoques distintos al mismo problema, con métricas reales para justificar cuál usar y cuándo.

## ✨ Características

- **4 algoritmos implementados desde cero**: BFS, DFS, Dijkstra y A* (con heurística Manhattan), cada uno como función pura, desacoplada de la interfaz gráfica.
- **Terreno con costo variable**: no todas las celdas cuestan lo mismo atravesarlas así se demuestra por qué Dijkstra/A* superan a BFS cuando hay pesos.
- **Animación en tiempo real** de la frontera de búsqueda y los nodos ya explorados, con colores distintos para cada estado.
- **Estadísticas en vivo**: nodos visitados, longitud del camino final y tiempo de ejecución en milisegundos, para cada corrida.
- **Generador de laberintos aleatorios** (`M`) para probar los algoritmos en escenarios distintos al instante.
- **Suite de pruebas** (`tests/test_algorithms.py`) que valida la corrección de los 4 algoritmos de forma independiente a la interfaz gráfica.
- **Arquitectura en capas**: modelo de datos (`grid.py`), lógica pura (`algorithms.py`), presentación (`renderer.py`) e interacción (`controller.py`) completamente separados.

## 📊 Resultado real de una corrida de prueba

En un laberinto de ejemplo con 10x10 celdas y un solo corredor disponible:

| Algoritmo | Nodos visitados | Longitud del camino | ¿Óptimo? |
|---|---|---|---|
| BFS | 88 | 19 | ✅ Sí |
| DFS | 55 | 47 | ❌ No |
| Dijkstra | 88 | 19 | ✅ Sí |
| **A\*** | **71** | **19** | ✅ Sí (y explorando **19% menos nodos** que BFS/Dijkstra) |

Esto no es una afirmación teórica es la salida real de `tests/test_algorithms.py` en este repositorio.

## 🛠️ Tecnologías

- **Python 3** (sin dependencias externas)
- **Turtle** (librería estándar) para el renderizado
- Estructuras de datos: colas, pilas y colas de prioridad (`heapq`)
- Complejidad algorítmica aplicada, no solo teórica

## 📁 Estructura del proyecto

```
pathfinding-visualizer/
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── capture_preview.py       # genera assets/preview.png
├── assets/
│   └── preview.png
├── tests/
│   └── test_algorithms.py   # pruebas de los 4 algoritmos, sin interfaz gráfica
└── src/
    ├── main.py               # punto de entrada
    ├── config.py              # colores, tamaños, costos — todo ajustable en un lugar
    ├── grid.py                 # modelo de datos de la cuadrícula
    ├── algorithms.py           # BFS, DFS, Dijkstra, A* (funciones puras)
    ├── renderer.py              # traduce el modelo a dibujo con turtle
    └── controller.py            # maneja clics, teclado y estadísticas en pantalla
```

## 🚀 Cómo ejecutarlo

Requiere Python 3 con soporte de `tkinter` (usado internamente por `turtle`).

```bash
git clone https://github.com/tu-usuario/pathfinding-visualizer.git
cd pathfinding-visualizer

# (Linux) si turtle no abre ventana:
sudo apt-get install python3-tk

python3 -m src.main
```

### Controles

| Acción | Control |
|---|---|
| Colocar inicio | Primer click |
| Colocar fin | Segundo click |
| Agregar/quitar muro | Click sobre una celda vacía |
| Agregar/quitar terreno con costo | Click derecho |
| Generar laberinto aleatorio | Tecla `M` |
| Ejecutar BFS / DFS / Dijkstra / A* | Teclas `1` `2` `3` `4` |
| Limpiar solo la búsqueda | Tecla `R` |
| Limpiar todo el tablero | Tecla `C` |

## ✈️ Correr las pruebas

```bash
python3 tests/test_algorithms.py
```

Valida que los 4 algoritmos encuentren caminos correctos, que BFS/A* coincidan en la longitud óptima, y que Dijkstra respete correctamente los costos de terreno.

## 🧠 Qué demuestra este proyecto

- Implementación correcta de algoritmos de grafos clásicos (no copiados de una librería).
- Separación de responsabilidades: modelo, lógica, presentación e interacción en módulos independientes.
- Uso de estructuras de datos apropiadas para cada algoritmo (cola, pila, heap).
- Pensamiento en términos de complejidad y rendimiento, con métricas reales para respaldarlo.
- Buenas prácticas: pruebas automatizadas, configuración centralizada, documentación clara.

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).

## 👤 Autor

Cristian Camilo Duque Franco — Estudiante de Análisis y Desarrollo de Software (SENA)
