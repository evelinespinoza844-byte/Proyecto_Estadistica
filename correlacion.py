# PROGRAMA: CORRELACION

def calcular_correlacion(x, y):

    print("\nCALCULO DE LA CORRELACION")

    n = len(x)

    suma_x = 0
    suma_y = 0
    suma_x2 = 0
    suma_y2 = 0
    suma_xy = 0

    # Calcular las sumas necesarias
    for i in range(n):
        suma_x += x[i]
        suma_y += y[i]
        suma_x2 += x[i] ** 2
        suma_y2 += y[i] ** 2
        suma_xy += x[i] * y[i]

    # Calcular el numerador
    numerador = n * suma_xy - suma_x * suma_y

    # Calcular el denominador
    parte_x = n * suma_x2 - suma_x ** 2
    parte_y = n * suma_y2 - suma_y ** 2

    denominador = (parte_x * parte_y) ** 0.5

    print("\n--- PROCEDIMIENTO ---")
    print("Suma de X:", suma_x)
    print("Suma de Y:", suma_y)
    print("Suma de X²:", suma_x2)
    print("Suma de Y²:", suma_y2)
    print("Suma de XY:", suma_xy)

    print("\nNumerador =", numerador)
    print("Parte X =", parte_x)
    print("Parte Y =", parte_y)
    print("Denominador =", denominador)

    if denominador != 0:
        correlacion = numerador / denominador

        print("\nCoeficiente de correlacion =", correlacion)

        if correlacion > 0:
            print("Existe una correlacion positiva.")
        elif correlacion < 0:
            print("Existe una correlacion negativa.")
        else:
            print("La correlacion lineal es nula.")

        return correlacion

    else:
        print("No es posible calcular la correlacion.")
        print("Uno de los conjuntos de datos no tiene variacion.")

        return None