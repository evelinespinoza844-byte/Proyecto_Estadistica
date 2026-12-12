import matplotlib.pyplot as plt

def graficar_xy(x, y):

    print("\nGRAFICA XY")

    plt.scatter(x, y)

    plt.title("Grafica XY")
    plt.xlabel("Valores de X")
    plt.ylabel("Valores de Y")
    plt.grid()

    plt.show()