class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

lis = []

cantidad = int(input("¿Cuántos productos desea registrar?: "))

for i in range(cantidad):
    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio: "))
    
    lis.append(Producto(nombre, precio))

print("\nPRODUCTOS\tPRECIO")
print("-----------------------")

for producto in lis:
    print(producto.nombre, "\t", producto.precio)
