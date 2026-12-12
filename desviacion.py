# PROGRAMA: DESVIACION ESTANDAR

def calcular_desviacion(datos):

    print("\nCALCULO DE LA DESVIACION ESTANDAR")

    n = len(datos)
    suma = 0

    # Calcular la media
    for dato in datos:
        suma = suma + dato

    media = suma / n

    print("\nMedia aritmetica =", media)

    # Calcular las diferencias al cuadrado
    suma_cuadrados = 0

    print("\n--- PROCEDIMIENTO ---")

    for i in range(n):
        diferencia = datos[i] - media
        cuadrado = diferencia ** 2
        suma_cuadrados = suma_cuadrados + cuadrado

        print("Dato:", datos[i])
        print("Diferencia:", diferencia)
        print("Cuadrado:", cuadrado)

    # Calcular desviacion poblacional
    varianza_poblacional = suma_cuadrados / n
    desviacion_poblacional = varianza_poblacional ** 0.5

    print("\nVarianza poblacional =", varianza_poblacional)
    print("Desviacion poblacional =", desviacion_poblacional)

    # Calcular desviacion muestral
    if n > 1:
        varianza_muestral = suma_cuadrados / (n - 1)
        desviacion_muestral = varianza_muestral ** 0.5

        print("\nVarianza muestral =", varianza_muestral)
        print("Desviacion muestral =", desviacion_muestral)
    else:
        print("Se necesitan al menos 2 datos para el calculo muestral.")

    return desviacion_poblacional