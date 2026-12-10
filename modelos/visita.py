class Visita:
    def __init__(self, conexion):
        self.conexion = conexion

    def listar(self):
        sql = """
            SELECT v.id_VIS AS id_visita,
                   v.nombrevisitante AS visitante,
                   v.identidad,
                   v.Descripcion AS motivo,
                   v.fecha_hora,
                   v.id_EMP AS id_empleado,
                   e.nombre AS empleado
            FROM visitas AS v
            INNER JOIN empleados AS e ON e.id_EMP = v.id_EMP
            ORDER BY v.fecha_hora DESC, v.id_VIS DESC
        """
        return self.conexion.consultar(sql)

    def listar_empleados(self):
        sql = "SELECT id_EMP, nombre FROM empleados ORDER BY nombre, id_EMP"
        return self.conexion.consultar(sql)

    def agregar(self, visitante, identidad, motivo, fecha_hora, id_empleado):
        sql = """
            INSERT INTO visitas
                (nombrevisitante, identidad, Descripcion, fecha_hora, id_EMP)
            VALUES (%s, %s, %s, %s, %s)
        """
        self.conexion.ejecutar(
            sql, (visitante, identidad, motivo, fecha_hora, id_empleado)
        )

    def modificar(self, id_visita, visitante, identidad, motivo, fecha_hora, id_empleado):
        sql = """
            UPDATE visitas
            SET nombrevisitante = %s, identidad = %s, Descripcion = %s,
                fecha_hora = %s, id_EMP = %s
            WHERE id_VIS = %s
        """
        self.conexion.ejecutar(
            sql, (visitante, identidad, motivo, fecha_hora, id_empleado, id_visita)
        )

    def eliminar(self, id_visita):
        sql = "DELETE FROM visitas WHERE id_VIS = %s"
        self.conexion.ejecutar(sql, (id_visita,))