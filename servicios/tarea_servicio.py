from modelos.tarea import Tarea


class TareaServicio:
    """
    Capa de servicios: contiene toda la lógica de negocio.
    No conoce nada de Tkinter ni de la interfaz gráfica.
    Esto permite cambiar la UI sin tocar la lógica.
    """

    def __init__(self):
        self._tareas: list[Tarea] = []
        self._contador_id = 0

    def agregar(self, descripcion: str) -> Tarea:
        """
        Crea una nueva tarea con la descripción indicada y la agrega a la lista.
        Retorna la tarea creada para que la UI pueda usarla directamente.
        Lanza ValueError si la descripción está vacía.
        """
        descripcion = descripcion.strip()
        if not descripcion:
            raise ValueError("La descripción no puede estar vacía.")
        self._contador_id += 1
        nueva = Tarea(self._contador_id, descripcion)
        self._tareas.append(nueva)
        return nueva

    def completar(self, id_tarea: int) -> Tarea:
        """
        Marca la tarea con el id dado como completada.
        Retorna la tarea actualizada.
        Lanza ValueError si el id no existe.
        """
        tarea = self._buscar_por_id(id_tarea)
        tarea.estado_completado = True
        return tarea

    def eliminar(self, id_tarea: int) -> None:
        """
        Elimina la tarea con el id dado de la lista.
        Lanza ValueError si el id no existe.
        """
        tarea = self._buscar_por_id(id_tarea)
        self._tareas.remove(tarea)

    def listar(self) -> list[Tarea]:
        """
        Retorna una copia de la lista de tareas.
        Usamos copia para evitar modificaciones externas accidentales.
        """
        return list(self._tareas)

    def _buscar_por_id(self, id_tarea: int) -> Tarea:
        """Método privado: busca una tarea por ID. Lanza error si no existe."""
        for t in self._tareas:
            if t.id == id_tarea:
                return t
        raise ValueError(f"No existe una tarea con id={id_tarea}.")