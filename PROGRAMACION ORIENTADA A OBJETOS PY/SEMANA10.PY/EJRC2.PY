class cliente:
    def __init__(self, nombre, DNI):
        self.nombre = nombre
        self.DNI = DNI

class producto:
    def __init__(self, nombre, marca, precio):
        self.nombre = nombre
        self.marca = marca
        self.precio = precio

class venta:
    def __init__(self, cliente, producto):
        self.cliente = cliente
        self.producto = producto

    def mostrar(self):
        
        print("cliente:", self.cliente.nombre)
        print("DNI:", self.cliente.DNI)
        print("producto:", self.producto.nombre)
        print("marca:", self.producto.marca)
        print("precio:", self.producto.precio)

n = input("Cliente:")
d = int(input(" DNI: "))
p = input(" producto:")
m = input (" marca: ")
o = float(input("precio:"))


clie1 = cliente(n , d )

prod1 = producto(p , m , o)

venta1 = venta(clie1, prod1)

venta1.mostrar()