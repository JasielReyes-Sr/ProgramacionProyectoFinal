from datetime import datetime


class Reporte:
    """Reporte: visitas de un día, con el empleado y el departamento visitado."""

    def __init__(self, conexion):
        self.db = conexion

    @staticmethod
    def validar_fecha(texto):
        texto = (texto or "").strip()
        if not texto:
            raise ValueError("La fecha es obligatoria.")
        try:
            return datetime.strptime(texto, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError(
                "Fecha inválida. Use el formato AAAA-MM-DD, por ejemplo 2026-12-07."
            )

    def visitas_por_fecha(self, texto_fecha):
        fecha = self.validar_fecha(texto_fecha)
        return self.db.consultar(
            """
            SELECT v.id_VIS, v.nombrevisitante, v.identidad, v.Descripcion,
                   v.fecha_hora, e.nombre AS empleado, d.nombre AS departamento
            FROM visitas v
            JOIN empleados e ON v.id_EMP = e.id_EMP
            JOIN departamentos d ON e.id_DEP = d.id_DEP
            WHERE DATE(v.fecha_hora) = %s
            ORDER BY v.fecha_hora
            """,
            (fecha,),
        )
