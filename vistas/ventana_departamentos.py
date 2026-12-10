import tkinter as tk
from tkinter import ttk, messagebox
from mysql.connector import Error

from controladores.departamento_controller import DepartamentoController


class VentanaDepartamentos(tk.Toplevel):
    def __init__(self, master, conexion):
        super().__init__(master)
        self.title("Departamentos")
        self.geometry("620x440")
        self.controlador = DepartamentoController(conexion)
        self.id_seleccionado = None
        self._crear_widgets()
        self.cargar_tabla()

    # Interfaz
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

    # Acciones
    def cargar_tabla(self):
        try:
            filas = self.controlador.listar()
        except Error as e:
            messagebox.showerror("Error", f"No se pudieron cargar los departamentos:\n{e}")
            return
        self.tabla.delete(*self.tabla.get_children())
        for f in filas:
            self.tabla.insert("", "end", values=(f["id_DEP"], f["nombre"], f["ubicacion"]))

    def seleccionar(self, _evento=None):
        sel = self.tabla.selection()
        if not sel:
            return
        id_dep, nombre, ubicacion = self.tabla.item(sel[0], "values")
        self.id_seleccionado = int(id_dep)
        self.var_nombre.set(nombre)
        self.var_ubicacion.set(ubicacion)

    def limpiar(self):
        self.id_seleccionado = None
        self.var_nombre.set("")
        self.var_ubicacion.set("")
        self.tabla.selection_remove(self.tabla.selection())

    def agregar(self):
        try:
            self.controlador.agregar(self.var_nombre.get(), self.var_ubicacion.get())
        except ValueError as e:
            messagebox.showwarning("Validación", str(e))
            return
        except Error as e:
            messagebox.showerror("Error", f"No se pudo agregar:\n{e}")
            return
        messagebox.showinfo("Éxito", "Departamento agregado.")
        self.limpiar()
        self.cargar_tabla()

    def modificar(self):
        try:
            self.controlador.modificar(
                self.id_seleccionado, self.var_nombre.get(), self.var_ubicacion.get()
            )
        except ValueError as e:
            messagebox.showwarning("Validación", str(e))
            return
        except Error as e:
            messagebox.showerror("Error", f"No se pudo modificar:\n{e}")
            return
        messagebox.showinfo("Éxito", "Departamento modificado.")
        self.limpiar()
        self.cargar_tabla()

    def eliminar(self):
        if self.id_seleccionado is not None:
            if not messagebox.askyesno("Confirmar", "¿Seguro que quieres eliminar este departamento?"):
                return
        try:
            self.controlador.eliminar(self.id_seleccionado)
        except ValueError as e:
            messagebox.showwarning("No se puede eliminar", str(e))
            return
        except Error as e:
            messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
            return
        messagebox.showinfo("Éxito", "Departamento eliminado.")
        self.limpiar()
        self.cargar_tabla()


# para probar mi parte
if __name__ == "__main__":
    from modelos.conexion import Conexion

    raiz = tk.Tk()
    raiz.withdraw()
    conexion = Conexion()
    ventana = VentanaDepartamentos(raiz, conexion)
    ventana.protocol("WM_DELETE_WINDOW", raiz.destroy)
    raiz.mainloop()
    conexion.cerrar()