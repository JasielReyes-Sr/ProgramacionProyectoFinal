import re
from datetime import datetime

from modelos.visita import Visita


class VisitaController:
    def __init__(self, conexion):
        self.modelo = Visita(conexion)

    def listar(self):
        return self.modelo.listar()

    def listar_empleados(self):
        return self.modelo.listar_empleados()

    def agregar(self, visitante, identidad, motivo, fecha_texto, id_empleado):
        datos = self.validar(visitante, identidad, motivo, fecha_texto, id_empleado)
        self.modelo.agregar(*datos)

    def modificar(self, id_visita, visitante, identidad, motivo, fecha_texto, id_empleado):
        datos = self.validar(visitante, identidad, motivo, fecha_texto, id_empleado)
        self.modelo.modificar(id_visita, *datos)

    def eliminar(self, id_visita):
        self.modelo.eliminar(id_visita)

    def validar(self, visitante, identidad, motivo, fecha_texto, id_empleado):
        visitante = visitante.strip()
        identidad = identidad.strip()
        motivo = motivo.strip()
        fecha_texto = fecha_texto.strip()

        if not visitante or not identidad or not motivo or not fecha_texto:
            raise ValueError("Completá todos los campos.")

        if len(visitante) > 100:
            raise ValueError("El nombre admite hasta 100 caracteres.")

        if len(motivo) > 200:
            raise ValueError("El motivo admite hasta 200 caracteres.")

        if len(identidad) > 20 or not re.fullmatch(r"[0-9]+(?:-[0-9]+)*", identidad):
            raise ValueError("Ingresá una identidad válida de hasta 20 caracteres.")

        if id_empleado is None:
            raise ValueError("Seleccioná un empleado.")

        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}", fecha_texto):
            raise ValueError("Usá el formato AAAA-MM-DD HH:MM:SS.")

        try:
            fecha_hora = datetime.strptime(fecha_texto, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            raise ValueError("La fecha o la hora ingresada no es válida.") from None

        if fecha_hora.year < 1000:
            raise ValueError("El año debe ser 1000 o posterior.")

        return visitante, identidad, motivo, fecha_hora, id_empleado