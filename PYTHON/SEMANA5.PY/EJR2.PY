#IMPRIMIR LA SUMATORIA DE LOS N PRIMEROS NUMEROS
import os
os.system("cls")

Num_ingreso=int(input("ingrese un numero: "))
def sumatoria(Num_ingreso):
    cont=1
    acomulador=0
    while cont<Num_ingreso:
        cont+=1
        acomulador=acomulador+cont
        cont+=1
    
    return acomulador
print("la sumatoria es:", sumatoria(Num_ingreso))