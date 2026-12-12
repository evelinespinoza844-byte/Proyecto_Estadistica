import matplotlib.pyplot as plt

def calcular_caja_bigote(datos):

    print("\nGRAFICA DE CAJA Y BIGOTE")

    ordenados = datos.copy()

    for i in range(len(ordenados) - 1):
        for j in range(len(ordenados) - 1 - i):
            if ordenados[j] > ordenados[j + 1]:
                temporal = ordenados[j]
                ordenados[j] = ordenados[j + 1]
                ordenados[j + 1] = temporal

    print("Datos ordenados:", ordenados)
    print("Minimo:", ordenados[0])
    print("Maximo:", ordenados[-1])

    plt.boxplot(datos)

    plt.title("Grafica de caja y bigote")
    plt.ylabel("Valores")
    plt.grid()
    plt.show()