class vehiculo:
    def __init__(self,nombre):
        self.nombre = nombre
class auto(vehiculo):
    pass

f=input("ingrese la marca de auto: ")
h=input("Ingrese el modelo del auto: ")

a=auto(f)

print("Marca:",a.nombre)
print("Modelo:",h)