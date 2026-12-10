class Departamento:
    """Modelo de la tabla departamentos. Solo consultas, sin validaciones."""

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        return self.db.consultar(
            "SELECT id_DEP, nombre, ubicacion FROM departamentos ORDER BY nombre"
        )

    def agregar(self, nombre, ubicacion):
        return self.db.ejecutar(
            "INSERT INTO departamentos (nombre, ubicacion) VALUES (%s, %s)",
            (nombre, ubicacion),
        )

    def modificar(self, id_dep, nombre, ubicacion):
        self.db.ejecutar(
            "UPDATE departamentos SET nombre = %s, ubicacion = %s WHERE id_DEP = %s",
            (nombre, ubicacion, id_dep),
        )

    def contar_empleados(self, id_dep):
        r = self.db.consultar(
            "SELECT COUNT(*) AS total FROM empleados WHERE id_DEP = %s", (id_dep,)
        )
        return r[0]["total"]

    def eliminar(self, id_dep):
        self.db.ejecutar("DELETE FROM departamentos WHERE id_DEP = %s", (id_dep,))