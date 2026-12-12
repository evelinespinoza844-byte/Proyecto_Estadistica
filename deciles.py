# PROGRAMA: DECILES

def calcular_deciles(datos):

    print("\nCALCULO DE DECILES")

    n = len(datos)
    ordenados = datos.copy()

    # Ordenar datos manualmente
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ordenados[j] > ordenados[j + 1]:
                temporal = ordenados[j]
                ordenados[j] = ordenados[j + 1]
                ordenados[j + 1] = temporal

    print("Datos ordenados:", ordenados)

    # Calcular los deciles
    print("\n--- RESULTADOS ---")

    for i in range(1, 10):

        posicion = (i / 10) * (n - 1)

        inferior = int(posicion)
        superior = inferior + 1
        fraccion = posicion - inferior

        if superior >= n:
            resultado = ordenados[inferior]
        else:
            resultado = ordenados[inferior] + fraccion * (
                ordenados[superior] - ordenados[inferior]
            )

        print("D" + str(i), "=", resultado)

    return