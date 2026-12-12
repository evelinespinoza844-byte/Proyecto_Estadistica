# PROGRAMA: ANALISIS DE CLUSTERS (K-MEANS)

def calcular_clusters(datos):

    print("\nANALISIS DE CLUSTERS")

    k = int(input("¿Cuantos grupos deseas formar?: "))

    if k <= 0 or k > len(datos):
        print("Cantidad de grupos no valida.")
        return

    # Seleccionar los primeros datos como centros iniciales
    centros = []

    for i in range(k):
        centros.append(datos[i])

    # Asignar los datos a los grupos
    grupos = []

    for i in range(k):
        grupos.append([])

    # Repetir el proceso
    for iteracion in range(10):

        grupos = [[] for i in range(k)]

        for dato in datos:

            distancia_menor = abs(dato - centros[0])
            grupo_cercano = 0

            for j in range(1, k):
                distancia = abs(dato - centros[j])

                if distancia < distancia_menor:
                    distancia_menor = distancia
                    grupo_cercano = j

            grupos[grupo_cercano].append(dato)

        # Actualizar los centros
        nuevos_centros = []

        for grupo in grupos:

            if len(grupo) > 0:
                suma = 0

                for dato in grupo:
                    suma += dato

                nuevo_centro = suma / len(grupo)
                nuevos_centros.append(nuevo_centro)
            else:
                nuevos_centros.append(centros[len(nuevos_centros)])

        centros = nuevos_centros

    # Mostrar resultados
    print("\n--- RESULTADOS ---")

    for i in range(k):
        print("\nGrupo", i + 1, ":", grupos[i])
        print("Centro del grupo:", centros[i])

    return grupos