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