class vehiculo:
    def __init__(self,marca,modelo):
        self.marca = marca
        self.modelo = modelo

class auto(vehiculo):
    pass

class motocicleta(vehiculo):
    pass


a = input("Ingrese la marca del auto:")
a2 = input("ingrese el modelo del auto:")

m = input("Ingrese la marca de la motocicleta:")
m2 = input("Ingrese el modelo de la motocicleta:")

n= auto(a,a2)
o = motocicleta(m,m2)

print("\n=====VEHÍCULOS=====")
print("Auto:",a)
print("Modelo:",a2)
print("\nMotocicleta:",m)
print("Modelo:",m2)