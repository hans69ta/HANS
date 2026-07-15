class Auto:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

i = input("Ingrese la marca del auto: ")
o = input("Ingrese el modelo del auto: ")

a = Auto(i, o)

print("Marca:", a.marca)
print("Modelo:", a.modelo)
