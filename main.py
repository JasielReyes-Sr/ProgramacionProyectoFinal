import ttkbootstrap as ttk
from modelos.conexion import Conexion
from vistas.ventana_reporte import VentanaReporte

db = Conexion()
raiz = ttk.Window(themename="flatly")
raiz.withdraw()
ventana = VentanaReporte(raiz, db)
ventana.protocol("WM_DELETE_WINDOW", raiz.destroy)
raiz.mainloop()