class stok:
    def __init__(self):
        self.stock = 0

    def set_stock(self, stock,des):
        if stock >= 0:
            self.__stock = stock
        if des <= 1500:
            self.stock=des
            print("tu saldo es:",des)
        else  
            print("stock incorrecto")
    def get_stock(self):
        return self.__stock

atok1 = stok()

try:
    hn = int(input("Ingrese el stok: "))
    atok1.set_stock(hn)

except:
    print("Error en el ingreso")
