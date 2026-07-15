#calcular cuanto se debe pagar al proveedor 
import os
os.system("cls")

def calcular_pago(deuda):
    impuesto= deuda*0.18
    total= deuda+impuesto
    return impuesto,total

def imprimir_voleta(proveedor,deuda,impuesto,total):
    print("-------BOLETA DE VENTA-------")
    print("Proveedor:",proveedor)
    print("Deuda: S/.",deuda)   
    print("Impuesto: S/.",impuesto)
    print("Total a pagar: S/.",total)
    print("-----------------------------")

proveedor=input("Ingrese el nombre del proveedor: ")
deuda=float(input("Ingrese la deuda con el proveedor: S/."))
impuesto,total=calcular_pago(deuda)
imprimir_voleta(proveedor,deuda,impuesto,total)
