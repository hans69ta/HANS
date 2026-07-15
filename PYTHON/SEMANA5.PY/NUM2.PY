import os
os.system("cls")
monto = float(input("monto a ahorrar: "))
interes = float(input("interes anual (%): "))

for i in range(1, 6):
    monto = monto * (1 + interes / 100)
    print(i, monto)  

print("---------------------------")


