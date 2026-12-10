# Sistema de Registro de Visitas
Integrantes: 
Jimy Soto
Nelson Sauceda
Angel Valencia
Ruben Gonzales

Librerías necesarias
pip install ttkbootstrap mysql-connector-python

Crear la base de datos con script.sql.
Copiar config.example.ini con el nombre config.ini y completar los datos de conexión
Con el ejecutable: colocar config.ini en la misma carpeta que RegistroVisitas.exe y abrirlo con doble clic.

Ejecutar en Linux (Ubuntu)
Desde el código, dentro de la carpeta del proyecto:
bash
sudo apt install -y python3-venv python3-tk
python3 -m venv .venv
.venv/bin/pip install ttkbootstrap mysql-connector-python
.venv/bin/python main.py
Con el ejecutable: colocar config.ini en la misma carpeta que RegistroVisitas y ejecutar:
bash
chmod +x RegistroVisitas
./RegistroVisitas
