class producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class venta:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

    def mostrar(self):
        total = self.producto.precio * self.cantidad

        print("nombre del producto :", self.producto.nombre)
        print("precio del producto :", self.producto.precio)
        print("cantidad :", self.cantidad)
        print("Total a pagar :" , total)

I = input(" nombre del producto:")
H = float(input(" precio del producto:"))
J = int(input(" cantidad :"))

p1 = producto(I , H)
v1 = venta(p1 , J)

v1.mostrar()