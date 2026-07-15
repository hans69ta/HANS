class Producto:
    def __init__(self, nombre):
        self.nombre = nombre

p1 = Producto("laptop")
p2 = Producto("celular")
productos = [p1, p2]

for productos in productos:
    print(productos.nombre)