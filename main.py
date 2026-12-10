import traceback
from tkinter import messagebox

import ttkbootstrap as ttk

from modelos.conexion import Conexion
from vistas.menu import Menu


def main():
    raiz = ttk.Window(themename="flatly")
    raiz.withdraw()
    try:
        db = Conexion()
        db.conectar()
    except (FileNotFoundError, ConnectionError) as e:
        messagebox.showerror("Error de conexión", str(e))
        raiz.destroy()
        return

    raiz.title("Registro de visitas")
    raiz.geometry("460x520")
    Menu(raiz, db)
    raiz.protocol("WM_DELETE_WINDOW", lambda: (db.cerrar(), raiz.destroy()))
    raiz.deiconify()
    raiz.mainloop()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        messagebox.showerror("Error", traceback.format_exc())