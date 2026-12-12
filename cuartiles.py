# PROGRAMA: CUARTILES

def calcular_cuartiles(datos):

    print("\nCALCULO DE CUARTILES")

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

    # Calcular cuartiles
    def obtener_mediana(lista):
        cantidad = len(lista)

        if cantidad % 2 == 0:
            return (lista[cantidad // 2 - 1] +
                    lista[cantidad // 2]) / 2
        else:
            return lista[cantidad // 2]

    if n % 2 == 0:
        mitad_inferior = ordenados[:n // 2]
        mitad_superior = ordenados[n // 2:]
    else:
        mitad_inferior = ordenados[:n // 2]
        mitad_superior = ordenados[n // 2 + 1:]

    q1 = obtener_mediana(mitad_inferior)
    q2 = obtener_mediana(ordenados)
    q3 = obtener_mediana(mitad_superior)

    print("\nPrimer cuartil (Q1):", q1)
    print("Segundo cuartil (Q2):", q2)
    print("Tercer cuartil (Q3):", q3)

    return q1, q2, q3