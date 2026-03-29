class Tarea:
    """
    Modelo que representa una tarea en la aplicación.
    Contiene los datos básicos: id, descripción y estado de completado.
    Separamos el modelo de la lógica y la interfaz (arquitectura por capas).
    """

    def __init__(self, id: int, descripcion: str):
        self.id = id
        self.descripcion = descripcion
        # El estado inicia en False: la tarea no está completada al crearse
        self.estado_completado = False

    def __repr__(self):
        estado = "[Hecho]" if self.estado_completado else "[ ]"
        return f"{estado} {self.descripcion}"