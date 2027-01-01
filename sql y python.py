import sqlite3
import pandas as pd

conexion = sqlite3.connect(r"C:\Users\Usuario\practica.db")

consulta = "SELECT nombre, stock FROM productos WHERE stock < 10 ORDER BY stock ASC;"
a_reponer = pd.read_sql_query(consulta, conexion)
conexion.close()

print(a_reponer)