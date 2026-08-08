"""
main.py
-------
Punto de entrada del visualizador. Configura la ventana y arranca
el bucle de eventos de turtle (clics y teclado manejados por Controller).

Ejecutar con:  python3 -m src.main
"""

import turtle

from . import config
from .controller import Controller


def setup_screen():
    screen = turtle.Screen()
    screen.setup(width=config.SCREEN_WIDTH, height=config.SCREEN_HEIGHT)
    screen.bgcolor(config.BG_COLOR)
    screen.title(config.TITLE)
    screen.tracer(0)
    return screen


def main():
    screen = setup_screen()
    Controller(screen)
    screen.mainloop()


if __name__ == "__main__":
    main()
