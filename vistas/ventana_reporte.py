from datetime import date

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox
from mysql.connector import Error

from modelos.reporte import Reporte


class VentanaReporte(ttk.Toplevel):
    def __init__(self, master, conexion):
        super().__init__(master=master, title="Reporte de visitas por fecha", size=(1000, 560))
        self.modelo = Reporte(conexion)
        self._crear_widgets()

    def _crear_widgets(self):
        ttk.Label(self, text="Reporte de visitas por fecha", font=("Arial", 16),
                  bootstyle=PRIMARY).pack(anchor="w", padx=20, pady=(15, 0))
        ttk.Label(self, text="Seleccionar día para visitas",
                  bootstyle=SECONDARY).pack(anchor="w", padx=20, pady=(0, 10))

        marco = ttk.Labelframe(self, text="Filtro", padding=15, bootstyle=PRIMARY)
        marco.pack(fill=X, padx=20, pady=5)

        ttk.Label(marco, text="Fecha:").pack(side=LEFT, padx=(0, 8))
        self.fecha = ttk.DateEntry(marco, dateformat="%Y-%m-%d", firstweekday=0,
                                   bootstyle=INFO, width=12)
        self.fecha.pack(side=LEFT, padx=(0, 15))
        ttk.Button(marco, text="Buscar", bootstyle=SUCCESS, command=self.buscar).pack(side=LEFT, padx=5)
        ttk.Button(marco, text="Hoy", bootstyle=INFO, command=self.poner_hoy).pack(side=LEFT, padx=5)
        ttk.Button(marco, text="Limpiar", bootstyle=DANGER, command=self.limpiar).pack(side=LEFT, padx=5)

        self.lbl_total = ttk.Label(marco, text="Visitas encontradas: 0",
                                   bootstyle=SECONDARY, padding=(10, 4))
        self.lbl_total.pack(side=RIGHT)

        columnas = [
            {"text": "Fecha y hora", "stretch": False, "width": 150},
            {"text": "Visitante", "stretch": True, "width": 150},
            {"text": "Identidad", "stretch": False, "width": 130},
            {"text": "Descripción", "stretch": True, "width": 190},
            {"text": "Empleado", "stretch": True, "width": 150},
            {"text": "Departamento", "stretch": True, "width": 150},
        ]
        self.tabla = ttk.Tableview(
            self, coldata=columnas, rowdata=[], paginated=True, pagesize=10,
            searchable=True, bootstyle=PRIMARY, autofit=False, autoalign=True,
        )
        self.tabla.pack(fill=BOTH, expand=True, padx=20, pady=15)

    def _fecha_texto(self):
        return self.fecha.entry.get().strip()

    def poner_hoy(self):
        self.fecha.entry.delete(0, END)
        self.fecha.entry.insert(0, date.today().isoformat())

    def limpiar(self):
        self.tabla.delete_rows()
        self.lbl_total.config(text="Visitas encontradas: 0")

    def buscar(self):
        try:
            filas = self.modelo.visitas_por_fecha(self._fecha_texto())
        except ValueError as e:
            Messagebox.show_warning(str(e), "Reporte", parent=self)
            return
        except Error as e:
            Messagebox.show_error(f"Error de base de datos: {e}", "Reporte", parent=self)
            return

        datos = [
            (
                f["fecha_hora"].strftime("%Y-%m-%d %H:%M:%S"),
                f["nombrevisitante"], f["identidad"], f["Descripcion"],
                f["empleado"], f["departamento"],
            )
            for f in filas
        ]
        self.tabla.delete_rows()
        self.tabla.insert_rows(0, datos)
        self.tabla.load_table_data()
        self.lbl_total.config(text=f"Visitas encontradas: {len(filas)}")

        if not filas:
            Messagebox.show_info("No hay visitas en esa fecha.", "Reporte", parent=self)