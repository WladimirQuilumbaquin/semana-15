import tkinter as tk
from tkinter import ttk, messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    """
    Capa UI: gestiona toda la interfaz gráfica con Tkinter.
    Solo se comunica con la lógica a través del TareaServicio.
    No contiene lógica de negocio directamente.
    """

    def __init__(self, root: tk.Tk, servicio: TareaServicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Lista de Tareas")
        self.root.geometry("600x450")
        self.root.resizable(True, True)

        self._construir_ui()
        self._vincular_eventos()

    def _construir_ui(self):
        """Crea y organiza todos los widgets de la ventana."""

        # --- Frame superior: entrada de texto y botón Añadir ---
        frame_entrada = tk.Frame(self.root, pady=10, padx=10)
        frame_entrada.pack(fill=tk.X)

        tk.Label(frame_entrada, text="Nueva tarea:").pack(side=tk.LEFT)

        self.entry_descripcion = tk.Entry(frame_entrada, width=40)
        self.entry_descripcion.pack(side=tk.LEFT, padx=6)

        btn_agregar = tk.Button(
            frame_entrada,
            text="Añadir Tarea",
            command=self._accion_agregar,
            bg="#4CAF50",
            fg="white",
            padx=6,
        )
        btn_agregar.pack(side=tk.LEFT, padx=4)

        # --- Frame central: lista de tareas (Treeview) ---
        frame_lista = tk.Frame(self.root, padx=10)
        frame_lista.pack(fill=tk.BOTH, expand=True)

        columnas = ("id", "estado", "descripcion")
        self.tree = ttk.Treeview(
            frame_lista,
            columns=columnas,
            show="headings",
            selectmode="browse",
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("estado", text="Estado")
        self.tree.heading("descripcion", text="Descripción")

        self.tree.column("id", width=40, anchor="center")
        self.tree.column("estado", width=80, anchor="center")
        self.tree.column("descripcion", width=400)

        # Tag visual para tareas completadas (texto gris)
        self.tree.tag_configure("completada", foreground="gray")

        scrollbar = ttk.Scrollbar(
            frame_lista, orient=tk.VERTICAL, command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # --- Frame inferior: botones de acción ---
        frame_botones = tk.Frame(self.root, pady=10, padx=10)
        frame_botones.pack(fill=tk.X)

        btn_completar = tk.Button(
            frame_botones,
            text="Marcar Completada",
            command=self._accion_completar,
            bg="#2196F3",
            fg="white",
            padx=6,
        )
        btn_completar.pack(side=tk.LEFT, padx=4)

        btn_eliminar = tk.Button(
            frame_botones,
            text="Eliminar",
            command=self._accion_eliminar,
            bg="#f44336",
            fg="white",
            padx=6,
        )
        btn_eliminar.pack(side=tk.LEFT, padx=4)

        self.lbl_estado = tk.Label(
            frame_botones, text="", fg="gray", font=("Arial", 9)
        )
        self.lbl_estado.pack(side=tk.RIGHT, padx=8)

    def _vincular_eventos(self):
        """
        Vincula eventos de teclado y ratón usando el método .bind().
        Adicional a los command= de los botones.
        """
        # Presionar Enter en el Entry agrega la tarea
        self.entry_descripcion.bind("<Return>", self._evento_enter)

        # Doble clic sobre un ítem en el Treeview lo marca como completado
        self.tree.bind("<Double-1>", self._evento_doble_clic)

    def _evento_enter(self, event):
        """
        Manejador del evento <Return> en el campo de entrada.
        El parámetro 'event' lo pasa Tkinter automáticamente con .bind().
        """
        self._accion_agregar()

    def _evento_doble_clic(self, event):
        """
        Manejador del evento <Double-1> (doble clic) sobre el Treeview.
        El parámetro 'event' lo pasa Tkinter automáticamente con .bind().
        """
        self._accion_completar()

    def _accion_agregar(self):
        """Lee el Entry, llama al servicio y actualiza el Treeview."""
        descripcion = self.entry_descripcion.get()
        try:
            tarea = self.servicio.agregar(descripcion)
            self.tree.insert(
                "",
                tk.END,
                iid=str(tarea.id),
                values=(tarea.id, "Pendiente", tarea.descripcion),
            )
            self.entry_descripcion.delete(0, tk.END)
            self.entry_descripcion.focus()
            self._mostrar_estado(f"Tarea '{tarea.descripcion}' añadida.")
        except ValueError as e:
            messagebox.showwarning("Atención", str(e))

    def _accion_completar(self):
        """Marca el ítem seleccionado como completado."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showinfo("Selección", "Selecciona una tarea primero.")
            return
        id_tarea = int(seleccion[0])
        try:
            tarea = self.servicio.completar(id_tarea)
            self.tree.item(
                str(id_tarea),
                values=(id_tarea, "[Hecho]", tarea.descripcion),
                tags=("completada",),
            )
            self._mostrar_estado(f"Tarea '{tarea.descripcion}' marcada como completada.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _accion_eliminar(self):
        """Elimina la tarea seleccionada."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showinfo("Selección", "Selecciona una tarea primero.")
            return
        id_tarea = int(seleccion[0])
        confirmar = messagebox.askyesno(
            "Confirmar", "¿Seguro que deseas eliminar esta tarea?"
        )
        if not confirmar:
            return
        try:
            self.servicio.eliminar(id_tarea)
            self.tree.delete(str(id_tarea))
            self._mostrar_estado("Tarea eliminada.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _mostrar_estado(self, mensaje: str):
        """Muestra un mensaje temporal en la barra de estado inferior."""
        self.lbl_estado.config(text=mensaje)
        self.root.after(3000, lambda: self.lbl_estado.config(text=""))