#QUE NUMERO ES MAYOR , MENOR Y SUMAR AMBOS NUMEROS
import os
os.system("cls")
n1=int(input("ingrese el primer numero: "))
n2=int(input("ingrese el segundo numero: "))
def comparar(n1,n2):
    if n1>n2:
        mayor=n1
        menor=n2
    else:
        mayor=n2
        menor=n1
    suma= n1+n2
    return mayor,menor,suma
print("el numero mayor es:", comparar(n1,n2)[0])
print("el numero menor es:", comparar(n1,n2)[1])
print("la suma es:", comparar(n1,n2)[2])

