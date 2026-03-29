"""
main.py — Punto de arranque y orquestador de la aplicación.

Responsabilidades:
  1. Crear la ventana principal de Tkinter (root).
  2. Instanciar el servicio (lógica de negocio).
  3. Instanciar la interfaz gráfica, inyectándole el servicio.
  4. Iniciar el bucle principal de eventos (mainloop).
"""

import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTkinter


def main():
    root = tk.Tk()
    servicio = TareaServicio()
    AppTkinter(root, servicio)
    root.mainloop()


if __name__ == "__main__":
    main()