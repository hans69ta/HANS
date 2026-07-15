class Cliente: 
    def __init__(self, nombre):
        self.nombre = nombre

class Producto: 
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Venta:    
    def __init__(self, cliente, producto, cantidad):
        self.cliente = cliente
        self.producto = producto
        self.cantidad = cantidad

    def mostrar(self):
        total = self.cantidad * self.producto.precio
        print("Cliente:", self.cliente.nombre)
        print("Producto:", self.producto.nombre)
        print("Precio Unitario:", self.producto.precio)
        print("Cantidad:", self.cantidad)
        print("Total a pagar:", total)

nom_cli = input("Ingrese el nombre del cliente: ")
nom_prod = input("Ingrese el nombre del producto: ")
precio_prod = float(input("Ingrese el precio del producto: ")) 
cant_prod = int(input("Ingrese la cantidad de productos: "))

c1 = Cliente(nom_cli)
p1 = Producto(nom_prod, precio_prod)
v1 = Venta(c1, p1, cant_prod)

v1.mostrar()




