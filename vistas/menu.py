import importlib

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox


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
            ("Departamentos", PRIMARY, self.abrir_departamentos),
            ("Empleados", INFO, self.abrir_empleados),
            ("Visitas", SUCCESS, self.abrir_visitas),
            ("Reporte por fecha", WARNING, self.abrir_reporte),
        ]
        for texto, estilo, comando in opciones:
            ttk.Button(self, text=texto, bootstyle=estilo, width=30,
                       command=comando).pack(pady=8, ipady=6)

        ttk.Button(self, text="Salir", bootstyle=DANGER, width=30,
                   command=self.salir).pack(pady=(25, 0))

    def _abrir(self, modulo, clase):
        try:
            mod = importlib.import_module(modulo)
        except ModuleNotFoundError as e:
            if e.name == modulo:
                Messagebox.show_info("Esta pantalla aún no está disponible.",
                                     "En construcción", parent=self.master)
                return
            raise
        getattr(mod, clase)(self.master, self.db)

    def abrir_departamentos(self):
        self._abrir("vistas.ventana_departamentos", "VentanaDepartamentos")

    def abrir_empleados(self):
        self._abrir("vistas.ventana_empleados", "VentanaEmpleados")

    def abrir_visitas(self):
        self._abrir("vistas.ventana_visitas", "VentanaVisitas")

    def abrir_reporte(self):
        self._abrir("vistas.ventana_reporte", "VentanaReporte")

    def salir(self):
        self.db.cerrar()
        self.master.destroy()