class producto:
    def __init__(self,nombre,precio):
        self.nombre = nombre
        self.precio = precio

class electronico(producto):
    pass

a = input("Ingrese el nombre del producto electronico:")
a2 =float(input("ingrese el precio del producto electronico:"))
a3 =float(input("ingrese la cantidad de producto:"))

a4 = a2 * a3
n= electronico(a,a2)

print("\n=====PRODUCTO=====")
print("Electronico:",a)
print("Precio:",a2)
print("total:",a4)
