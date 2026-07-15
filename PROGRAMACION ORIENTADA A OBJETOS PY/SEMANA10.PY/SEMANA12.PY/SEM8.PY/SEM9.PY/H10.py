class producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

lista_productos = []

for i in range(2):
    n = input("Ingrese el producto: ")
    p = float(input("Ingrese el precio: "))

    va = producto(n, p)
    lista_productos.append(va)

print("\nLISTA DE PRODUCTOS")

for e in lista_productos:
    if e.precio >= 100:
        descuento = e.precio * 0.10
    else:
        descuento = 0
    
    preciofinal = e.precio - descuento
    
    print("\nProducto: ", e.nombre, "\nPrecio: ", e.precio, "\nDescuento: ", descuento, "\nPrecio final:", preciofinal)
