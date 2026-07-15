import os
os.system("cls")

def suma_coleccion():
    numeros = []
    total_indices = int(input("Ingrese el número de índices: "))

    for i in range(total_indices):
        valor = float(input(f"Ingrese el número {i+1}: "))
        numeros.append(valor)

    print("\nNúmeros ingresados:", numeros)
    print("Suma total:", sum(numeros))

suma_coleccion()
