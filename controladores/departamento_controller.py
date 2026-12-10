from modelos.departamento import Departamento


class DepartamentoController:
    """Controlador: valida los datos y aplica las reglas antes de usar el modelo."""

    def __init__(self, conexion):
        self.modelo = Departamento(conexion)

    # Validaciones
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

    # Operaciones
    def listar(self):
        return self.modelo.listar()

    def agregar(self, nombre, ubicacion):
        nombre, ubicacion = self.validar(nombre, ubicacion)
        return self.modelo.agregar(nombre, ubicacion)

    def modificar(self, id_dep, nombre, ubicacion):
        if id_dep is None:
            raise ValueError("Selecciona un departamento de la tabla.")
        nombre, ubicacion = self.validar(nombre, ubicacion)
        self.modelo.modificar(id_dep, nombre, ubicacion)

    def eliminar(self, id_dep):
        if id_dep is None:
            raise ValueError("Selecciona un departamento de la tabla.")
        if self.modelo.contar_empleados(id_dep) > 0:
            raise ValueError(
                "No se puede eliminar: el departamento tiene empleados asignados."
            )
        self.modelo.eliminar(id_dep)