class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        print("Saldo actual:", self.saldo)

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print("Saldo actual:", self.saldo)
        else:
            print("Saldo insuficiente")


titular = input("Ingrese titular: ")
saldo = float(input("Ingrese saldo inicial: "))

cuenta = CuentaBancaria(titular, saldo)

monto_dep = float(input("Ingrese monto a depositar: "))
cuenta.depositar(monto_dep)

monto_ret = float(input("Ingrese monto a retirar: "))
cuenta.retirar(monto_ret)