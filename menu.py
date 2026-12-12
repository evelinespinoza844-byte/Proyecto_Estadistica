import sqlite3
import os

# IMPORTAR LOS PROGRAMAS
from media import calcular_media
from mediana import calcular_mediana
from moda import calcular_moda
from varianza import calcular_varianza
from desviacion import calcular_desviacion
from covarianza import calcular_covarianza
from histograma import calcular_histograma
from ajuste_curva import calcular_ajuste_curva
from correlacion import calcular_correlacion
from matriz_correlacion import calcular_matriz_correlacion
from caja_bigote import calcular_caja_bigote
from cuartiles import calcular_cuartiles
from deciles import calcular_deciles
from clusters import calcular_clusters
from grafica_xy import graficar_xy


# UBICACION DE LA BASE DE DATOS
carpeta_proyecto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO_BD = os.path.join(carpeta_proyecto, "Datos", "estadistica.db")


# AGREGAR ESTUDIANTE
def ingresar_estudiante():
    print("\n--- AGREGAR ESTUDIANTE ---")

    nombre = input("Nombre del estudiante: ")
    horas = float(input("Horas de estudio: "))
    asistencia = float(input("Porcentaje de asistencia: "))
    calificacion = float(input("Calificacion: "))
    tareas = int(input("Tareas entregadas: "))

    conexion = sqlite3.connect(ARCHIVO_BD)
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO estudiantes
        (estudiante, horas_estudio, asistencia, calificacion, tareas_entregadas)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, horas, asistencia, calificacion, tareas))

    conexion.commit()
    conexion.close()

    print("\nEstudiante agregado correctamente.")


# CONSULTAR ESTUDIANTES
def consultar_estudiantes():
    print("\n--- ESTUDIANTES REGISTRADOS ---")

    conexion = sqlite3.connect(ARCHIVO_BD)
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT estudiante, horas_estudio, asistencia,
               calificacion, tareas_entregadas
        FROM estudiantes
    """)

    estudiantes = cursor.fetchall()
    conexion.close()

    for estudiante in estudiantes:
        print(estudiante)

    print("\nTotal de estudiantes:", len(estudiantes))


# OBTENER DATOS DE LA BASE DE DATOS
def obtener_datos_bd():
    print("\n--- CALCULOS CON LA BASE DE DATOS ---")
    print("1. Horas de estudio")
    print("2. Asistencia")
    print("3. Calificaciones")
    print("4. Tareas entregadas")

    opcion = input("Selecciona la variable: ")

    columnas = {
        "1": "horas_estudio",
        "2": "asistencia",
        "3": "calificacion",
        "4": "tareas_entregadas"
    }

    if opcion not in columnas:
        print("Opcion no valida.")
        return None

    conexion = sqlite3.connect(ARCHIVO_BD)
    cursor = conexion.cursor()

    columna = columnas[opcion]

    cursor.execute(f"SELECT {columna} FROM estudiantes")
    resultados = cursor.fetchall()

    conexion.close()

    datos = [fila[0] for fila in resultados]

    if len(datos) < 2:
        print("No hay suficientes datos registrados.")
        return None

    print("\nDatos obtenidos de la base de datos:", datos)

    return datos

# OBTENER DOS VARIABLES DE LA BASE DE DATOS
def obtener_pares_bd():
    print("\n--- CALCULOS CON DOS VARIABLES DE LA BASE DE DATOS ---")
    print("1. Horas de estudio")
    print("2. Asistencia")
    print("3. Calificaciones")
    print("4. Tareas entregadas")

    columnas = {
        "1": "horas_estudio",
        "2": "asistencia",
        "3": "calificacion",
        "4": "tareas_entregadas"
    }

    opcion_x = input("\nSelecciona la variable X: ")
    opcion_y = input("Selecciona la variable Y: ")

    if opcion_x not in columnas or opcion_y not in columnas:
        print("Opcion no valida.")
        return None, None

    conexion = sqlite3.connect(ARCHIVO_BD)
    cursor = conexion.cursor()

    columna_x = columnas[opcion_x]
    columna_y = columnas[opcion_y]

    cursor.execute(f"""
        SELECT {columna_x}, {columna_y}
        FROM estudiantes
    """)

    resultados = cursor.fetchall()
    conexion.close()

    x = [fila[0] for fila in resultados]
    y = [fila[1] for fila in resultados]

    if len(x) < 2:
        print("No hay suficientes datos.")
        return None, None

    print("\nDatos X:", x)
    print("Datos Y:", y)

    return x, y



# INGRESAR DATOS INDEPENDIENTES
def ingresar_datos_manuales():
    print("\n--- INGRESAR DATOS MANUALES ---")

    cantidad = int(input("¿Cuantos datos deseas ingresar?: "))

    if cantidad < 2:
        print("Ingresa al menos 2 datos.")
        return None

    datos = []

    for i in range(cantidad):
        numero = float(input(f"Ingresa el dato {i + 1}: "))
        datos.append(numero)

    print("\nDatos ingresados:", datos)
    print("Estos datos no se guardaron en la base de datos.")

    return datos


# INGRESAR PARES X Y
def ingresar_pares():
    print("\n--- INGRESAR PARES X Y ---")

    cantidad = int(input("¿Cuantos pares deseas ingresar?: "))

    if cantidad < 2:
        print("Ingresa al menos 2 pares.")
        return None, None

    x = []
    y = []

    for i in range(cantidad):
        dato_x = float(input(f"Ingrese X{i + 1}: "))
        dato_y = float(input(f"Ingrese Y{i + 1}: "))

        x.append(dato_x)
        y.append(dato_y)

    print("\nDatos X:", x)
    print("Datos Y:", y)
    print("Estos datos no se guardaron en la base de datos.")

    return x, y


# MENU DE CALCULOS CON DATOS SIMPLES
def menu_datos(datos):
    while True:
        print("\n===== CALCULOS ESTADISTICOS =====")
        print("1. Media")
        print("2. Mediana")
        print("3. Moda")
        print("4. Varianza")
        print("5. Desviacion estandar")
        print("6. Histograma")
        print("7. Caja y bigote")
        print("8. Cuartiles")
        print("9. Deciles")
        print("10. Analisis de clusters")
        print("11. Regresar")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            calcular_media(datos)
        elif opcion == "2":
            calcular_mediana(datos)
        elif opcion == "3":
            calcular_moda(datos)
        elif opcion == "4":
            calcular_varianza(datos)
        elif opcion == "5":
            calcular_desviacion(datos)
        elif opcion == "6":
            calcular_histograma(datos)
        elif opcion == "7":
            calcular_caja_bigote(datos)
        elif opcion == "8":
            calcular_cuartiles(datos)
        elif opcion == "9":
            calcular_deciles(datos)
        elif opcion == "10":
            calcular_clusters(datos)
        elif opcion == "11":
            break
        else:
            print("Opcion no valida.")


# MENU DE CALCULOS CON PARES X Y
def menu_pares(x, y):
    while True:
        print("\n===== CALCULOS CON X Y =====")
        print("1. Covarianza")
        print("2. Ajuste de curva")
        print("3. Correlacion")
        print("4. Matriz de correlacion")
        print("5. Grafica XY")
        print("6. Regresar")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            calcular_covarianza(x, y)
        elif opcion == "2":
            calcular_ajuste_curva(x, y)
        elif opcion == "3":
            calcular_correlacion(x, y)
        elif opcion == "4":
            datos_matriz = {"X": x, "Y": y}
            calcular_matriz_correlacion(datos_matriz)
        elif opcion == "5":
            graficar_xy(x, y)
        elif opcion == "6":
            break
        else:
            print("Opcion no valida.")


# MENU PRINCIPAL
def menu():
    datos = None
    x = None
    y = None

    while True:
        print("\n===== PROYECTO DE ESTADISTICA =====")
        print("1. Agregar estudiante a la base de datos")
        print("2. Consultar estudiantes")
        print("3. Ingresar datos independientes")
        print("4. Realizar calculos con datos ingresados")
        print("5. Ingresar pares X y Y")
        print("6. Realizar calculos con pares X y Y")
        print("7. Realizar calculos con la base de datos")
        print("8. Calculos con dos variables de la base de datos")
        print("9. Salir")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            ingresar_estudiante()

        elif opcion == "2":
            consultar_estudiantes()

        elif opcion == "3":
            datos = ingresar_datos_manuales()

        elif opcion == "4":
            if datos is not None:
                menu_datos(datos)
            else:
                print("Primero debes ingresar los datos.")

        elif opcion == "5":
            x, y = ingresar_pares()

        elif opcion == "6":
            if x is not None and y is not None:
                menu_pares(x, y)
            else:
                print("Primero debes ingresar los pares X y Y.")

        elif opcion == "7":
            datos = obtener_datos_bd()
            if datos is not None:
                menu_datos(datos)

        elif opcion == "8":
            x, y = obtener_pares_bd()
            if x is not None and y is not None:
                 menu_pares(x, y)

        elif opcion == "9":
          print("Programa finalizado.")
          break

        else:
            print("Opcion no valida.")


menu()