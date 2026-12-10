import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

from mysql.connector import Error

from controladores.visita_controller import VisitaController


FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"


class VentanaVisitas(tk.Toplevel):
    def __init__(self, master, conexion):
        super().__init__(master)
        self.title("Registro de visitas")
        self.geometry("900x490")

        self.controlador = VisitaController(conexion)
        self.id_seleccionado = None
        self.empleados = {}
        self.visitas = {}

        self.visitante = tk.StringVar()
        self.identidad = tk.StringVar()
        self.motivo = tk.StringVar()
        self.fecha = tk.StringVar(value=datetime.now().strftime(FORMATO_FECHA))

        self.crear_controles()
        self.cargar_datos()

    def crear_controles(self):
        formulario = ttk.LabelFrame(self, text="Datos de la visita")
        formulario.pack(fill="x", padx=10, pady=10)
        formulario.columnconfigure(1, weight=1)

        campos = (
            ("Visitante", self.visitante),
            ("Identidad", self.identidad),
            ("Motivo", self.motivo),
            ("Fecha y hora (AAAA-MM-DD HH:MM:SS)", self.fecha),
        )

        for fila, (etiqueta, variable) in enumerate(campos):
            ttk.Label(formulario, text=etiqueta).grid(
                row=fila, column=0, padx=6, pady=4, sticky="w"
            )
            ttk.Entry(formulario, textvariable=variable).grid(
                row=fila, column=1, padx=6, pady=4, sticky="ew"
            )

        ttk.Label(formulario, text="Empleado").grid(
            row=4, column=0, padx=6, pady=4, sticky="w"
        )
        self.combo_empleados = ttk.Combobox(formulario, state="readonly")
        self.combo_empleados.grid(row=4, column=1, padx=6, pady=4, sticky="ew")

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=10)

        acciones = (
            ("Registrar", self.registrar),
            ("Modificar", self.modificar),
            ("Eliminar", self.eliminar),
            ("Limpiar", self.limpiar),
            ("Actualizar lista", self.cargar_datos),
        )

        for texto, accion in acciones:
            ttk.Button(botones, text=texto, command=accion).pack(side="left", padx=3)

        marco_tabla = ttk.Frame(self)
        marco_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        columnas = ("id", "visitante", "identidad", "motivo", "fecha", "empleado")
        self.tabla = ttk.Treeview(
            marco_tabla, columns=columnas, show="headings", selectmode="browse"
        )

        encabezados = ("ID", "Visitante", "Identidad", "Motivo", "Fecha y hora", "Empleado")
        anchos = (45, 170, 120, 180, 160, 160)

        for columna, encabezado, ancho in zip(columnas, encabezados, anchos):
            self.tabla.heading(columna, text=encabezado)
            self.tabla.column(columna, width=ancho)

        scroll = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    def cargar_datos(self):
        try:
            empleados = self.controlador.listar_empleados()
            visitas = self.controlador.listar()
        except (Error, ConnectionError) as error:
            messagebox.showerror("Error al cargar los datos", str(error), parent=self)
            return

        self.empleados = {
            f"{empleado['nombre']} ({empleado['id_EMP']})": empleado["id_EMP"]
            for empleado in empleados
        }
        self.combo_empleados.configure(values=list(self.empleados))

        self.tabla.delete(*self.tabla.get_children())
        self.visitas.clear()

        for visita in visitas:
            id_fila = str(visita["id_visita"])
            self.visitas[id_fila] = visita
            self.tabla.insert(
                "", "end", iid=id_fila,
                values=(
                    visita["id_visita"],
                    visita["visitante"],
                    visita["identidad"],
                    visita["motivo"],
                    visita["fecha_hora"].strftime(FORMATO_FECHA),
                    visita["empleado"],
                ),
            )

        self.limpiar()

    def seleccionar(self, evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return

        visita = self.visitas[seleccion[0]]
        self.id_seleccionado = visita["id_visita"]
        self.visitante.set(visita["visitante"])
        self.identidad.set(visita["identidad"])
        self.motivo.set(visita["motivo"])
        self.fecha.set(visita["fecha_hora"].strftime(FORMATO_FECHA))
        self.combo_empleados.set(f"{visita['empleado']} ({visita['id_empleado']})")

    def datos_formulario(self):
        return (
            self.visitante.get(),
            self.identidad.get(),
            self.motivo.get(),
            self.fecha.get(),
            self.empleados.get(self.combo_empleados.get()),
        )

    def registrar(self):
        self.ejecutar(
            self.controlador.agregar, "Visita registrada.", *self.datos_formulario()
        )

    def modificar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning("Modificar", "Seleccioná una visita.", parent=self)
            return

        self.ejecutar(
            self.controlador.modificar,
            "Visita modificada.",
            self.id_seleccionado,
            *self.datos_formulario(),
        )

    def eliminar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning("Eliminar", "Seleccioná una visita.", parent=self)
            return

        confirmar = messagebox.askyesno(
            "Eliminar visita", "¿Querés eliminar la visita seleccionada?", parent=self
        )
        if confirmar:
            self.ejecutar(
                self.controlador.eliminar, "Visita eliminada.", self.id_seleccionado
            )

    def ejecutar(self, operacion, mensaje, *datos):
        try:
            operacion(*datos)
        except ValueError as error:
            messagebox.showwarning("Revisá los datos", str(error), parent=self)
            return
        except (Error, ConnectionError) as error:
            messagebox.showerror("Error de base de datos", str(error), parent=self)
            return

        self.limpiar()
        self.cargar_datos()
        messagebox.showinfo("Visitas", mensaje, parent=self)

    def limpiar(self):
        self.id_seleccionado = None
        self.visitante.set("")
        self.identidad.set("")
        self.motivo.set("")
        self.fecha.set(datetime.now().strftime(FORMATO_FECHA))
        self.combo_empleados.set("")

        seleccion = self.tabla.selection()
        if seleccion:
            self.tabla.selection_remove(*seleccion)