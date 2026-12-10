from datetime import date
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox
from ttkbootstrap.tableview import Tableview
from mysql.connector import Error
from modelos.reporte import Reporte

class ventanaReporte(ttk.Toplevel):
    def _imit_(self, master, conexion):
        super()._init_(master=master, title="Reporte de visitas por fecha", size=(1000,560))
        self.modelo = Reporte(conexion)
        self._crear_widgets()

    def _crear_widgets(self):
        ttk.Label(self, text="Reporte de visitas por fecha", font=("Arial", 16), bootstyle=PRIMARY).pack(anchor="w", padx=20, pady=(15, 0))
        ttk.Label(self, text="Selecionar dia para visitas", bootstyle=SECONDARY).pack(anchor="w", padx=20, pady=(0, 10))
        marco = ttk.LabelFrame(self, text="Filtro", padding=15, bootstyle=PRIMARY)
        marco.pack(fill=X, padx=20, pady=5)

        ttk.Label(marco, text="Fecha:").pack(side=LEFT, padx=(0, 8))
        self.fecha = ttk.DateEntry(marco, dateformat="%Y-%m-%d", firstweekday=0, bootstyle=INFO, width=12)
        self.fecha.pack(side=LEFT, padx=(0, 15))
        ttk.Button(marco, text="Buscar", bootstyle=SUCCESS, command=self.buscar).pack(side=LEFT, padx=(5))
        ttk.Button(marco, text="Hoy", bootstyle=INFO, command=self.poner_hoy).pack(side=LEFT, padx=(5))
        ttk.Button(marco, text="Limpiar", bootstyle=DANGER, command=self.limpiar).pack(side=LEFT, padx=(5))

        self.lbl.total = ttk.Label(marco, text="visitas encontradas: 0", bootstyle=SECONDARY, padding=(10, 4))

        self.lbl.total.pack(side=RIGHT)

        columnas = [
            {"text": "Fecha y hora", "stretch": False, "width": 150},
            {"text": "Visitante", "stretch": True, "width": 150},
            {"text": "Identidad", "stretch": False, "width": 130},
            {"text": "Descripción", "stretch": True, "width": 190},
            {"text": "Empleado", "stretch": True, "width": 150},
            {"text": "Departamento", "stretch": True, "width": 150},
        ]

        self.tabla = Tableview(
            self, coldata=columnas, rowdata=[], paginated=True, pagesize=10,
            searchable=True, bootstyle=PRIMARY, autofit=False, autoalign=True,
        )
        self.tabla.pack(fill=BOTH, expand=True, padx=20, pady=15)
        
