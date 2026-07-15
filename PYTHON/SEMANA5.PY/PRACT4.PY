#HALLAR LA RESISTENCIA EN SERIE Y EN PARALELO
import os
os.system("cls")
def resistencia_serie(r1,r2):
    return r1+r2
def resistencia_paralelo(r1,r2):
    return (r1*r2)/(r1+r2)
r1=float(input("ingrese la resistencia 1: "))
r2=float(input("ingrese la resistencia 2: "))
print("la resistencia en serie es:", resistencia_serie(r1,r2))
print("la resistencia en paralelo es:", resistencia_paralelo(r1,r2))