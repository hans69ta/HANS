class cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class producto:
    def __init__(self, nombre):
        self.nombre = nombre

class venta:
    def __init__(self, cliente, producto):
        self.cliente = cliente
        self.producto = producto

    def mostrar(self):
        print("Cliente:", self.cliente.nombre)
        print("Producto:", self.producto.nombre)

clie1 = cliente("jose")
prod1 = producto("laptop")
venta1 = venta(clie1, prod1)

venta1.mostrar()