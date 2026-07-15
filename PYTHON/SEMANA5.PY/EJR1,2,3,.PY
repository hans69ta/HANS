from _operator import invert
import os
os.system("cls")

#ejercicio 1
suma=0
for num in range(1,101,2):
  suma=suma+num
  print("la suma es :",suma)
print("---------------------------")
#ejercicio 2
for i in range(100,20,-3):
    if i%2==1:
        print(i)
print("---------------------------")
#ejercicio 3
for i in range(1,100,5):
        print(i)
else:
    print("fin")
print("---------------------------")
#ejercicio 4
i = 0
for letra in "hola":
    i += 1
    print("cantidad de letras:", i)
print("---------------------------")
#ejercicio 5
f:str=str(input("ingrese una palabra: "))
for i in range (1): print(f[::-1])
 



