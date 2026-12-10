import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from vistas.ventana_departamentos import VentanaDepartamentos
from vistas.ventana_empleados import VentanaEmpleados
from vistas.ventana_visitas import VentanaVisitas
from vistas.ventana_reporte import VentanaReporte


class Menu(ttk.Frame):
    def __init__(self, master, conexion):
        super().__init__(master, padding=30)
        self.pack(fill=BOTH, expand=True)
        self.master = master
        self.db = conexion
        self._crear_widgets()

    def _crear_widgets(self):
        ttk.Label(self, text="Sistema de Registro de Visitas",
                  font=("Arial", 16), bootstyle=PRIMARY).pack(pady=(0, 5))
        ttk.Label(self, text="Seleccione una opción",
                  bootstyle=SECONDARY).pack(pady=(0, 25))

        opciones = [
            ("Departamentos", PRIMARY, VentanaDepartamentos),
            ("Empleados", INFO, VentanaEmpleados),
            ("Visitas", SUCCESS, VentanaVisitas),
            ("Reporte por fecha", WARNING, VentanaReporte),
        ]
        for texto, estilo, ventana in opciones:
            ttk.Button(self, text=texto, bootstyle=estilo, width=30,
                       command=lambda v=ventana: v(self.master, self.db)
                       ).pack(pady=8, ipady=6)

        ttk.Button(self, text="Salir", bootstyle=DANGER, width=30,
                   command=self.salir).pack(pady=(25, 0))

    def salir(self):
        self.db.cerrar()
        self.master.destroy()