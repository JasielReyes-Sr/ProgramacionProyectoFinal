class Departamento:
    """Modelo de la tabla departamentos. Recibe la Conexion ya creada."""

    def __init__(self, conexion):
        self.db = conexion


#validacion

    @staticmethod
    def validar(nombre, ubicacion):
        nombre = (nombre or "").strip()
        ubicacion = (ubicacion or "").strip()
        if not nombre:
            raise ValueError("El nombre del departamento es obligatorio.")
        if not ubicacion:
            raise ValueError("La ubicación es obligatoria.")
        if len(nombre) > 100:
            raise ValueError("El nombre no puede pasar de 100 caracteres.")
        if len(ubicacion) > 100:
            raise ValueError("La ubicación no puede pasar de 100 caracteres.")
        return nombre, ubicacion
