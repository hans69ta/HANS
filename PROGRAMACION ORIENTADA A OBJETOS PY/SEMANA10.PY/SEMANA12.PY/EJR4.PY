class Producto:
    def __init__(self):
        self.__precio = 0

    def set_precio(self, precio):
        if precio >= 0:
            self.__precio = precio
        else:
            print("Precio incorrecto")

    def get_precio(self):
        return self.__precio

producto = Producto()

try:
    numero = float(input("Ingrese el precio del producto: "))
    producto.set_precio(numero)
    if numero >= 0:
        print("Precio registrado:", producto.get_precio())
except:
    print("Error en el dato")