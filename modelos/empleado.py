class Empleado:

    def __init__(self, conexion):
        self.db = conexion

    @staticmethod
    def validar(nombre, cargo, id_dep):
        nombre = (nombre or "").strip()
        cargo = (cargo or "").strip()
        if not nombre:
            raise ValueError("El nombre del empleado es obligatorio.")
        if not cargo:
            raise ValueError("El cargo es obligatorio.")
        if id_dep is None:
            raise ValueError("Debes seleccionar un departamento.")
        if len(nombre) > 100:
            raise ValueError("El nombre no puede pasar de 100 caracteres.")
        if len(cargo) > 100:
            raise ValueError("El cargo no puede pasar de 100 caracteres.")
        return nombre, cargo, id_dep

    def listar(self):
        return self.db.consultar(
            "SELECT e.id_EMP, e.nombre, e.cargo, e.id_DEP, "
            "d.nombre AS departamento "
            "FROM empleados e "
            "JOIN departamentos d ON e.id_DEP = d.id_DEP "
            "ORDER BY e.nombre"
        )

    def agregar(self, nombre, cargo, id_dep):
        nombre, cargo, id_dep = self.validar(nombre, cargo, id_dep)
        return self.db.ejecutar(
            "INSERT INTO empleados (nombre, cargo, id_DEP) VALUES (%s, %s, %s)",
            (nombre, cargo, id_dep),
        )
    
    def modificar(self, id_emp, nombre, cargo, id_dep):
        nombre, cargo, id_dep = self.validar(nombre, cargo, id_dep)
        self.db.ejecutar(
            "UPDATE empleados SET nombre = %s, cargo = %s, id_DEP = %s "
            "WHERE id_EMP = %s",
            (nombre, cargo, id_dep, id_emp),
        )

    def tiene_visitas(self, id_emp):
        r = self.db.consultar(
            "SELECT COUNT(*) AS total FROM visitas WHERE id_EMP = %s", (id_emp,)
        )
        return r[0]["total"] > 0

    def eliminar(self, id_emp):
        if self.tiene_visitas(id_emp):
            raise ValueError(
                "No se puede eliminar: el empleado tiene visitas registradas."
            )
        self.db.ejecutar("DELETE FROM empleados WHERE id_EMP = %s", (id_emp,))