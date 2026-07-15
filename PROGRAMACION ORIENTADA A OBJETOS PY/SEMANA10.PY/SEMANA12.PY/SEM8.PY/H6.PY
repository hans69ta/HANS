class animal:
    def __init__(self,nombre):
        self.nombre = nombre

class perro(animal):
    pass

no = input("ingrese el nombre del perro:")
ra = input("ingres la raza del perro:")

p = perro(no)
print("El perro es: ",p.nombre)
print("La raza es: ",ra)