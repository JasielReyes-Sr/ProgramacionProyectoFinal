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

#consultas  


    def listar(self):
        return self.db.consultar(
            "SELECT id_DEP, nombre, ubicacion FROM departamentos ORDER BY nombre"
        )

    def agregar(self, nombre, ubicacion):
        nombre, ubicacion = self.validar(nombre, ubicacion)
        return self.db.ejecutar(
            "INSERT INTO departamentos (nombre, ubicacion) VALUES (%s, %s)",
            (nombre, ubicacion),
        )

    def modificar(self, id_dep, nombre, ubicacion):
        nombre, ubicacion = self.validar(nombre, ubicacion)
        self.db.ejecutar(
            "UPDATE departamentos SET nombre = %s, ubicacion = %s WHERE id_DEP = %s",
            (nombre, ubicacion, id_dep),
        )

    def tiene_empleados(self, id_dep):
        r = self.db.consultar(
            "SELECT COUNT(*) AS total FROM empleados WHERE id_DEP = %s", (id_dep,)
        )
        return r[0]["total"] > 0

    def eliminar(self, id_dep):
        if self.tiene_empleados(id_dep):
            raise ValueError(
                "No se puede eliminar: el departamento tiene empleados asignados."
            )
        self.db.ejecutar("DELETE FROM departamentos WHERE id_DEP = %s", (id_dep,))