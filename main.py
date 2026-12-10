import traceback

import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox

from modelos.conexion import Conexion
from vistas.menu import Menu


def main():
    try:
        db = Conexion()
        db.conectar()
    except (FileNotFoundError, ConnectionError) as e:
        Messagebox.show_error(str(e), "Error de conexión")
        return

    raiz = ttk.Window(themename="flatly")
    raiz.title("Registro de visitas")
    raiz.geometry("460x520")
    Menu(raiz, db)
    raiz.protocol("WM_DELETE_WINDOW", lambda: (db.cerrar(), raiz.destroy()))
    raiz.mainloop()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        input("Error. Presiona Enter para cerrar...")