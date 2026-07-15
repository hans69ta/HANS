class empleado:
    def __init__(self, nombre):
        self.nombre = nombre
    
class administrador(empleado):
    pass

class vendedor(empleado):
    pass

ing=input("ingrese nombre del administrador: ")
ingr = input("ingrese nombre del vendedor: ")

a1 = administrador(ing)
v1 = vendedor(ingr)

print("El administrador es: ",a1.nombre)
print("El vendedor es: ",v1.nombre)
