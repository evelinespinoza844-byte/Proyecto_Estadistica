# PROGRAMA: COVARIANZA

def calcular_covarianza(x, y):

    print("\nCALCULO DE LA COVARIANZA")

    n = len(x)

    suma_x = 0
    suma_y = 0

    # Calcular las sumas
    for i in range(n):
        suma_x = suma_x + x[i]
        suma_y = suma_y + y[i]

    # Calcular las medias
    media_x = suma_x / n
    media_y = suma_y / n

    # Calcular los productos de las diferencias
    suma_productos = 0

    print("\n--- PROCEDIMIENTO ---")
    print("Datos X:", x)
    print("Datos Y:", y)
    print("Media de X =", media_x)
    print("Media de Y =", media_y)

    for i in range(n):
        diferencia_x = x[i] - media_x
        diferencia_y = y[i] - media_y

        producto = diferencia_x * diferencia_y
        suma_productos = suma_productos + producto

        print("\nPar", i + 1)
        print("X - Media X =", diferencia_x)
        print("Y - Media Y =", diferencia_y)
        print("Producto =", producto)

    # Calcular covarianzas
    covarianza_poblacional = suma_productos / n

    print("\nSuma de productos =", suma_productos)
    print("Covarianza poblacional =", covarianza_poblacional)

    if n > 1:
        covarianza_muestral = suma_productos / (n - 1)
        print("Covarianza muestral =", covarianza_muestral)
    else:
        print("Se necesitan al menos 2 pares para la covarianza muestral.")

    return covarianza_poblacional