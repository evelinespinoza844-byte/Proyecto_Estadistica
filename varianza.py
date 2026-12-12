# PROGRAMA: VARIANZA

def calcular_varianza(datos):

    print("\nCALCULO DE LA VARIANZA")

    n = len(datos)
    suma = 0

    # Calcular la media
    for dato in datos:
        suma = suma + dato

    media = suma / n

    # Calcular las diferencias al cuadrado
    suma_cuadrados = 0

    print("\n--- PROCEDIMIENTO ---")
    print("Media =", suma, "/", n, "=", media)

    for i in range(n):
        diferencia = datos[i] - media
        cuadrado = diferencia ** 2
        suma_cuadrados = suma_cuadrados + cuadrado

        print(datos[i], "-", media, "=", diferencia)
        print("Diferencia al cuadrado =", cuadrado)

    # Calcular varianza poblacional
    varianza_poblacional = suma_cuadrados / n

    print("\nSuma de cuadrados =", suma_cuadrados)
    print("Varianza poblacional =", varianza_poblacional)

    # Calcular varianza muestral
    if n > 1:
        varianza_muestral = suma_cuadrados / (n - 1)
        print("Varianza muestral =", varianza_muestral)
    else:
        print("Se necesitan al menos 2 datos para la varianza muestral.")

    return varianza_poblacional