import tkinter as tk
from tkinter import ttk, messagebox
from mysql.connector import Error

from modelos.departamento import Departamento


class VentanaDepartamentos(tk.Toplevel):
    def __init__(self, master, conexion):
        super().__init__(master)
        self.title("Departamentos")
        self.geometry("620x440")
        self.modelo = Departamento(conexion)
        self.id_seleccionado = None
        self._crear_widgets()
        self.cargar_tabla()

    #Inferfaz
    
    def _crear_widgets(self):
        marco = ttk.LabelFrame(self, text="Datos del departamento")
        marco.pack(fill="x", padx=10, pady=10)

        ttk.Label(marco, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.var_nombre = tk.StringVar()
        ttk.Entry(marco, textvariable=self.var_nombre, width=40).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(marco, text="Ubicación:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.var_ubicacion = tk.StringVar()
        ttk.Entry(marco, textvariable=self.var_ubicacion, width=40).grid(row=1, column=1, padx=5, pady=5)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=10)
        ttk.Button(botones, text="Agregar", command=self.agregar).pack(side="left", padx=3)
        ttk.Button(botones, text="Modificar", command=self.modificar).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", command=self.eliminar).pack(side="left", padx=3)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=3)

        cont = ttk.Frame(self)
        cont.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabla = ttk.Treeview(
            cont, columns=("id", "nombre", "ubicacion"), show="headings", height=10
        )
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("ubicacion", text="Ubicación")
        self.tabla.column("id", width=50, anchor="center")
        self.tabla.column("nombre", width=230)
        self.tabla.column("ubicacion", width=230)
        scroll = ttk.Scrollbar(cont, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)