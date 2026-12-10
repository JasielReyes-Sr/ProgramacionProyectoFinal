from modelos.conexion import Conexion
from modelos.reporte import Reporte

db = Conexion()
for f in Reporte(db).visitas.por_fecha_fecha("2026-12-07"):
    print(f["nombrevisitante"], f["empleado"], f["departamento"])
db.cerrar()

