# PROGRAMA: MEDIANA

def calcular_mediana(datos):

    print("\nCALCULO DE LA MEDIANA")

    n = len(datos)

    # Copiar los datos para no modificar los originales
    ordenados = datos.copy()

    # Ordenar los datos manualmente
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ordenados[j] > ordenados[j + 1]:
                temporal = ordenados[j]
                ordenados[j] = ordenados[j + 1]
                ordenados[j + 1] = temporal

    # Calcular la mediana
    if n % 2 != 0:
        posicion = n // 2
        mediana = ordenados[posicion]
    else:
        posicion1 = n // 2 - 1
        posicion2 = n // 2
        mediana = (ordenados[posicion1] + ordenados[posicion2]) / 2

    # Mostrar procedimiento
    print("\n--- PROCEDIMIENTO ---")
    print("Datos originales:", datos)
    print("Datos ordenados:", ordenados)

    if n % 2 != 0:
        print("Cantidad impar de datos")
        print("Mediana =", ordenados[posicion])
    else:
        print("Cantidad par de datos")
        print("Mediana = (", ordenados[posicion1],
              "+", ordenados[posicion2], ") / 2")

    print("Mediana:", mediana)

    return mediana