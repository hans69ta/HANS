#tiket de cambio
import os
os.system("cls")
monto=float(input("Ingrese el monto en soles:"))
tipo_de_cambio=float(input("ingrese el tipo de cambio: "))

print("-------------------------------")
print("      TIKET DE CAMBIO          ")
print("-------------------------------")
print("monto en soles: | s/.",monto)
print("tipo de cambio  | S/.",tipo_de_cambio)
print("-------------------------------")
total=monto/tipo_de_cambio
print("Equi. en Dolares| $.",total)
print()
print()
print()





print("-------------------------------")
print("      firma del cliente        ")