# Modelo
class ModeloProveedor:
    def __init__(self):
        pass

    def calcular_impuesto(self, deuda_total):
        return deuda_total * 0.18

    def calcular_total_con_impuesto(self, deuda_total):
        impuesto = self.calcular_impuesto(deuda_total)
        return deuda_total + impuesto

# Vista
class VistaProveedor:
    def pedir_datos_proveedor(self):
        proveedor = input("Ingrese el nombre del proveedor: ")
        try:
            deuda_total = float(input("Ingrese el total de la deuda: "))
            if deuda_total < 0:
                print("La deuda no puede ser negativa.")
                return None, None
        except ValueError:
            print("Entrada inválida. Ingrese un número para la deuda.")
            return None, None
        return proveedor, deuda_total

    def mostrar_boleta(self, proveedor, deuda_total, impuesto, total_con_impuesto):
        print("---------------- Boleta de Pedido ----------------")
        print(f"Proveedor: {proveedor}")
        print(f"Deuda Total: ${deuda_total:.2f}")
        print(f"Impuesto (18%): ${impuesto:.2f}")
        print(f"Total a Pagar: ${total_con_impuesto:.2f}")
        print("--------------------------------------------------")

# Controlador
class ControladorProveedor:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def procesar_pago(self):
        proveedor, deuda_total = self.vista.pedir_datos_proveedor()
        if proveedor is None or deuda_total is None:
            return

        impuesto = self.modelo.calcular_impuesto(deuda_total)
        total_con_impuesto = self.modelo.calcular_total_con_impuesto(deuda_total)

        self.vista.mostrar_boleta(proveedor, deuda_total, impuesto, total_con_impuesto)

# Main 
if __name__ == "__main__":
    modelo = ModeloProveedor()
    vista = VistaProveedor()
    controlador = ControladorProveedor(modelo, vista)
    controlador.procesar_pago()