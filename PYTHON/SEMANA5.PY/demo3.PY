#CONTAR LAS LETRAS DE UNA PALABRA
import os
os.system("cls")

palabra = input("ingresa una palabra: ")
contador = 0
triangulo = ""

while contador < len(palabra):
    triangulo += palabra[contador]
    print(triangulo)
    contador += 1
