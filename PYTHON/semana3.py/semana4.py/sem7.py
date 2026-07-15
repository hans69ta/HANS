
#
import math
import os
os.system("cls")
# radio=float(input("ingrese el radio:"))
# altura=float(input("ingrese la altura:"))
# def area_cilindro(radio,altura):
#     areac=2*math .pi*radio*(radio+altura)
#     return areac
# print("el area del cilindro es: %.2f", area_cilindro(radio,altura))

#ctrl k + c


#calculadora
op=input("ingrese operador: ")
n1=int(input("ingrese n°1: "))
n2=int(input("ingrese n°2: "))
def operacion(op,n1,n2):
    if  (op =="s" or op=="S"):
        resultado = n1+n2
    elif(op=="r" or op=="R"):
        resultado = n1-n2
    elif(op=="m" or op== "M"):
        resultado = n1*n2
    elif(op=="d" or op== "D"):
        if n2==0:
            resultado="la division es indeterminada"
        else:
            resultado = n1/n2
    return resultado

print("el resultado es:", operacion(op,n1,n2))
 