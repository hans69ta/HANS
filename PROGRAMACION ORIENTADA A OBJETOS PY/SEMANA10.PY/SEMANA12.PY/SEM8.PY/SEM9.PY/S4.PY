class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self):
        print("Empleado de la empresa")

class Administrador(Empleado):
    def mostrar(self):
        print("Nombre:", self.nombre)
        super().mostrar()  
        print("Cargo: Administrador del sistema")

class Vendedor(Empleado):
    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Cargo: Vendedor de productos")

HA = input("Ingrese el nombre del administrador: ")
HA1: str = input("Ingrese el nombre del vendedor: ")

a1 = Administrador(HA)
v1 = Vendedor(HA1)


print("\n--- DATOS DEL ADMINISTRADOR ---")
a1.mostrar()

print("\n--- DATOS DEL VENDEDOR ---")
v1.mostrar()
