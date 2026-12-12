# PROGRAMA: MODA

def calcular_moda(datos):

    print("\nCALCULO DE LA MODA")

    n = len(datos)

    # Calcular frecuencias manualmente
    frecuencias = []

    for i in range(n):
        contador = 0

        for j in range(n):
            if datos[i] == datos[j]:
                contador = contador + 1

        frecuencias.append(contador)

    # Encontrar la frecuencia mayor
    mayor = frecuencias[0]

    for i in range(n):
        if frecuencias[i] > mayor:
            mayor = frecuencias[i]

    # Identificar las modas
    modas = []

    for i in range(n):
        if frecuencias[i] == mayor:
            repetido = False

            for j in range(i):
                if datos[i] == datos[j]:
                    repetido = True

            if repetido == False:
                modas.append(datos[i])

    # Mostrar procedimiento
    print("\n--- PROCEDIMIENTO ---")
    print("Datos ingresados:", datos)
    print("Frecuencias:", frecuencias)
    print("Frecuencia mayor:", mayor)
    print("Moda(s):", modas)

    if mayor == 1:
        print("No existe una moda unica: todos los datos aparecen una vez.")

    return modas