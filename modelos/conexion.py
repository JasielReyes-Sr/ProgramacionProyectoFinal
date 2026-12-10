import configparser
import os
import sys
import mysql.connector
from mysql.connector import Error


class Conexion:
    def __init__(self):
        if getattr(sys, "frozen", False):
            base = os.path.dirname(sys.executable)
        else:
            base = os.path.join(os.path.dirname(__file__), "..")
        ruta = os.path.join(base, "config.ini")
        config = configparser.ConfigParser()
        if not config.read(ruta):
            raise FileNotFoundError("No se encontro config.ini.")
        self.datos = dict(config["mysql"])
        self.conn = None

    def conectar(self):
        try:
            self.conn = mysql.connector.connect(
                host=self.datos["host"],
                port=int(self.datos["port"]),
                user=self.datos["user"],
                password=self.datos["password"],
                database=self.datos["database"],
                use_pure=True
            )
            return self.conn
        except Error as e:
            raise ConnectionError(f"Error al conectar a la base de datos: {e}")

    def ejecutar(self, sql, params=None):
        """INSERT, UPDATE, DELETE"""
        if self.conn is None or not self.conn.is_connected():
            self.conectar()
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, params or ())
            self.conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()

    def consultar(self, sql, params=None):
        """SELECT"""
        if self.conn is None or not self.conn.is_connected():
            self.conectar()
        cursor = self.conn.cursor(dictionary=True)
        try:
            cursor.execute(sql, params or ())
            return cursor.fetchall()
        finally:
            cursor.close()

    def cerrar(self):
        if self.conn is not None and self.conn.is_connected():
            self.conn.close()