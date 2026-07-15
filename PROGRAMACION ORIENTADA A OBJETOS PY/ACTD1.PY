class producto:
    def __init__(self, nombre, precio , cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
    
    def tot_pagar(self):
        total = self.precio * self.cantidad
        print("El total a pagar es:", total)

nom = input("Ingrese el nombre del producto: ")
pre = float(input("Ingrese el precio: "))
can = int(input("Ingrese la cantidad: "))

prod = producto(nom, pre, can)
prod.tot_pagar()