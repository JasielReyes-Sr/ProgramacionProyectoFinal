import tkinter as tk
from tkinter import ttk, messagebox
from mysql.connector import Error

from modelos.empleado import Empleado
from modelos.departamento import Departamento


class VentanaEmpleados(tk.Toplevel):
    def __init__(self, master, conexion):
        super().__init__(master)
        self.title("Empleados")
        self.geometry("720x480")
        self.modelo = Empleado(conexion)
        self.modelo_dep = Departamento(conexion)
        self.id_seleccionado = None
        self.ids_dep = []   # ids de departamento, en el mismo orden que el combobox
        self.filas = {}     # id_EMP -> fila completa
        self._crear_widgets()
        self.cargar_departamentos()
        self.cargar_tabla()

    # Interfaz

    def _crear_widgets(self):
        marco = ttk.LabelFrame(self, text="Datos del empleado")
        marco.pack(fill="x", padx=10, pady=10)

        ttk.Label(marco, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.var_nombre = tk.StringVar()
        ttk.Entry(marco, textvariable=self.var_nombre, width=40).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(marco, text="Cargo:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.var_cargo = tk.StringVar()
        ttk.Entry(marco, textvariable=self.var_cargo, width=40).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(marco, text="Departamento:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.combo_dep = ttk.Combobox(marco, state="readonly", width=37)
        self.combo_dep.grid(row=2, column=1, padx=5, pady=5)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=10)
        ttk.Button(botones, text="Agregar", command=self.agregar).pack(side="left", padx=3)
        ttk.Button(botones, text="Modificar", command=self.modificar).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", command=self.eliminar).pack(side="left", padx=3)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=3)

        cont = ttk.Frame(self)
        cont.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabla = ttk.Treeview(
            cont,
            columns=("id", "nombre", "cargo", "departamento"),
            show="headings",
            height=10,
        )
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("cargo", text="Cargo")
        self.tabla.heading("departamento", text="Departamento")
        self.tabla.column("id", width=50, anchor="center")
        self.tabla.column("nombre", width=200)
        self.tabla.column("cargo", width=150)
        self.tabla.column("departamento", width=200)
        scroll = ttk.Scrollbar(cont, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    # Datos

    def cargar_departamentos(self):
        """Llena el combobox con una consulta a la tabla departamentos."""
        try:
            deps = self.modelo_dep.listar()
        except (Error, ConnectionError) as e:
            messagebox.showerror("Error", f"No se pudieron cargar los departamentos:\n{e}")
            return
        self.ids_dep = [d["id_DEP"] for d in deps]
        self.combo_dep["values"] = [d["nombre"] for d in deps]

    def cargar_tabla(self):
        self.tabla.delete(*self.tabla.get_children())
        self.filas = {}
        try:
            for f in self.modelo.listar():
                self.filas[f["id_EMP"]] = f
                self.tabla.insert(
                    "", "end", iid=str(f["id_EMP"]),
                    values=(f["id_EMP"], f["nombre"], f["cargo"], f["departamento"]),
                )
        except (Error, ConnectionError) as e:
            messagebox.showerror("Error", f"No se pudieron cargar los empleados:\n{e}")

    def _id_dep_elegido(self):
        i = self.combo_dep.current()
        return self.ids_dep[i] if i >= 0 else None

    # Acciones

    def seleccionar(self, _evento=None):
        sel = self.tabla.selection()
        if not sel:
            return
        fila = self.filas[int(sel[0])]
        self.id_seleccionado = fila["id_EMP"]
        self.var_nombre.set(fila["nombre"])
        self.var_cargo.set(fila["cargo"])
        if fila["id_DEP"] in self.ids_dep:
            self.combo_dep.current(self.ids_dep.index(fila["id_DEP"]))

    def limpiar(self):
        self.id_seleccionado = None
        self.var_nombre.set("")
        self.var_cargo.set("")
        self.combo_dep.set("")
        self.tabla.selection_remove(self.tabla.selection())

    def agregar(self):
        try:
            self.modelo.agregar(
                self.var_nombre.get(), self.var_cargo.get(), self._id_dep_elegido()
            )
        except ValueError as e:
            messagebox.showwarning("Validación", str(e))
            return
        except (Error, ConnectionError) as e:
            messagebox.showerror("Error", f"No se pudo agregar:\n{e}")
            return
        messagebox.showinfo("Listo", "Empleado agregado.")
        self.limpiar()
        self.cargar_tabla()

    def modificar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning("Validación", "Selecciona un empleado de la tabla.")
            return
        try:
            self.modelo.modificar(
                self.id_seleccionado, self.var_nombre.get(),
                self.var_cargo.get(), self._id_dep_elegido(),
            )
        except ValueError as e:
            messagebox.showwarning("Validación", str(e))
            return
        except (Error, ConnectionError) as e:
            messagebox.showerror("Error", f"No se pudo modificar:\n{e}")
            return
        messagebox.showinfo("Listo", "Empleado modificado.")
        self.limpiar()
        self.cargar_tabla()

    def eliminar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning("Validación", "Selecciona un empleado de la tabla.")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar este empleado?"):
            return
        try:
            self.modelo.eliminar(self.id_seleccionado)
        except ValueError as e:
            messagebox.showwarning("No se puede eliminar", str(e))
            return
        except (Error, ConnectionError) as e:
            messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            return
        messagebox.showinfo("Listo", "Empleado eliminado.")
        self.limpiar()
        self.cargar_tabla()
