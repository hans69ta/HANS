class vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def __str__(self):
        return f"{self.marca} - {self.modelo}"

class auto(vehiculo):
    pass

class motocicleta(vehiculo):
    pass

n = auto(input("Marca del auto: "), input("Modelo del auto: "))
o = motocicleta(input("Marca de la motocicleta: "), input("Modelo de la motocicleta: "))

print("\n=== VEHÍCULOS ===")
print(n)
print(o)