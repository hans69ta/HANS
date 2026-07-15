class Producto:
    def __init__(self):
        self.__precio = 0.0

    def set_precio(self, precio):
        if precio >= 0:
            self.__precio = precio
        else:
            print("Error: El precio debe ser mayor o igual a cero.")

    def get_precio(self):
        return self.__precio

def registrar_producto():
    item = Producto()
    try:
        entrada = float(input("Ingrese el precio del producto: "))
        item.set_precio(entrada)
        
        if entrada >= 0:
            print(f"Precio registrado: {item.get_precio():.2f}")
            
    except ValueError:
        print("Error: Ingrese un valor numérico válido.")

if __name__ == "__main__":
    registrar_producto()