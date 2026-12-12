# PROGRAMA: AJUSTE DE CURVA LINEAL

def calcular_ajuste_curva(x, y):

    print("\nAJUSTE DE CURVA POR MINIMOS CUADRADOS")

    n = len(x)

    suma_x = 0
    suma_y = 0
    suma_xy = 0
    suma_x2 = 0

    # Calcular las sumas
    for i in range(n):
        suma_x = suma_x + x[i]
        suma_y = suma_y + y[i]
        suma_xy = suma_xy + x[i] * y[i]
        suma_x2 = suma_x2 + x[i] ** 2

    # Calcular pendiente y ordenada al origen
    denominador = n * suma_x2 - suma_x ** 2

    if denominador != 0:

        b = (n * suma_xy - suma_x * suma_y) / denominador
        a = (suma_y - b * suma_x) / n

        # Mostrar procedimiento
        print("\n--- PROCEDIMIENTO ---")
        print("Datos X:", x)
        print("Datos Y:", y)
        print("Cantidad de puntos:", n)
        print("Suma de X:", suma_x)
        print("Suma de Y:", suma_y)
        print("Suma de XY:", suma_xy)
        print("Suma de X al cuadrado:", suma_x2)

        print("\nPendiente:")
        print("b =", b)

        print("\nOrdenada al origen:")
        print("a =", a)

        # Mostrar ecuacion
        print("\n--- ECUACION DE LA RECTA ---")
        print("y =", a, "+", b, "x")

        # Calcular valores estimados
        print("\n--- VALORES ESTIMADOS ---")

        for i in range(n):
            y_estimado = a + b * x[i]
            print("Para X =", x[i], "Y estimado =", y_estimado)

        return a, b

    else:
        print("No es posible calcular el ajuste lineal.")
        print("Los valores de X no permiten obtener una pendiente unica.")
        return None