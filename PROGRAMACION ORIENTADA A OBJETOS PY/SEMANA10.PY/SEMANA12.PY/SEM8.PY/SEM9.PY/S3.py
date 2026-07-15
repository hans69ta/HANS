class Empleado:
    def mostrar(self):
        print("Empleado de la empresa")

class Administrador(Empleado):
    def mostrar(self):
        super().mostrar()
        print("Administrador del sistema")

class Vendedor(Empleado):
    def mostrar(self):
        print("Vendedor de productos")

h1 = Administrador()
h1.mostrar()

t2 = Vendedor()
t2.mostrar()
