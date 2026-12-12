import sqlite3
import csv
import os

archivo_csv = "/home/evelyn/proyecto_estadistica/base_estudiantes.csv"
carpeta_datos = os.path.dirname(os.path.abspath(__file__))
archivo_bd = os.path.join(carpeta_datos, "estadistica.db")

conexion = sqlite3.connect(archivo_bd)
cursor = conexion.cursor()

# Eliminar la tabla anterior para crearla con las columnas correctas
cursor.execute("DROP TABLE IF EXISTS estudiantes")

# Crear tabla nueva
cursor.execute("""
CREATE TABLE estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    estudiante TEXT,
    horas_estudio REAL,
    asistencia REAL,
    calificacion REAL,
    tareas_entregadas INTEGER
)
""")

# Importar los estudiantes
with open(archivo_csv, "r", encoding="utf-8-sig", newline="") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        cursor.execute("""
            INSERT INTO estudiantes
            (estudiante, horas_estudio, asistencia, calificacion, tareas_entregadas)
            VALUES (?, ?, ?, ?, ?)
        """, (
            fila["Estudiante"],
            float(fila["Horas_estudio"]),
            float(fila["Asistencia"]),
            float(fila["Calificacion"]),
            int(fila["Tareas_entregadas"])
        ))

conexion.commit()

# Comprobar registros
cursor.execute("SELECT COUNT(*) FROM estudiantes")
cantidad = cursor.fetchone()[0]

conexion.close()

print("Base de datos actualizada correctamente.")
print("Estudiantes registrados:", cantidad)