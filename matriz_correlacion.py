# PROGRAMA: MATRIZ DE CORRELACION

def calcular_matriz_correlacion(datos):

    print("\nMATRIZ DE CORRELACION")

    nombres = list(datos.keys())
    cantidad = len(nombres)

    # Calcular las medias
    medias = {}

    for nombre in nombres:
        suma = 0

        for valor in datos[nombre]:
            suma += valor

        medias[nombre] = suma / len(datos[nombre])

    # Calcular la matriz
    matriz = []

    for nombre_x in nombres:
        fila = []

        for nombre_y in nombres:

            x = datos[nombre_x]
            y = datos[nombre_y]

            n = len(x)

            suma_xy = 0
            suma_x2 = 0
            suma_y2 = 0

            for i in range(n):
                suma_xy += (x[i] - medias[nombre_x]) * (y[i] - medias[nombre_y])
                suma_x2 += (x[i] - medias[nombre_x]) ** 2
                suma_y2 += (y[i] - medias[nombre_y]) ** 2

            denominador = (suma_x2 * suma_y2) ** 0.5

            if denominador != 0:
                correlacion = suma_xy / denominador
            else:
                correlacion = None

            fila.append(correlacion)

        matriz.append(fila)

    # Mostrar resultados
    print("\n--- MATRIZ DE CORRELACION ---")

    print("Variable", end="\t")

    for nombre in nombres:
        print(nombre, end="\t")

    for i in range(cantidad):
        print("\n" + nombres[i], end="\t")

        for valor in matriz[i]:
            if valor is None:
                print("No definida", end="\t")
            else:
                print(round(valor, 4), end="\t")

    print("\n")

    return matriz