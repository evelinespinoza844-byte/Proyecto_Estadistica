import matplotlib.pyplot as plt

def calcular_histograma(datos):

    print("\nCONSTRUCCION DE UN HISTOGRAMA")

    n = len(datos)
    k = int(input("¿Cuantos intervalos deseas utilizar?: "))

    if k <= 0:
        print("La cantidad de intervalos debe ser mayor que cero.")
        return

    menor = min(datos)
    mayor = max(datos)

    plt.hist(datos, bins=k, edgecolor="black")

    plt.title("Histograma")
    plt.xlabel("Valores")
    plt.ylabel("Frecuencia")
    plt.grid(axis="y")
    plt.show()