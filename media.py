# PROGRAMA: MEDIA ARITMETICA

def calcular_media(datos):

    print("\nCALCULO DE LA MEDIA ARITMETICA")

    n = len(datos)
    suma = 0

    # Sumar los datos
    for dato in datos:
        suma = suma + dato

    # Aplicar la formula
    media = suma / n

    # Mostrar procedimiento
    print("\n--- PROCEDIMIENTO ---")
    print("Formula: Media = Suma de los datos / Cantidad")
    print("Datos:", datos)
    print("Suma de los datos:", suma)
    print("Cantidad de datos:", n)
    print("Operacion:", suma, "/", n)
    print("Media aritmetica:", media)

    return media