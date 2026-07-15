actual = int(input("Ingrese el año actual: "))

if (actual % 4 == 0 and actual % 100 != 0) or (actual % 400 == 0):
    print(f"El año {actual} es bisiesto")
else:
    print(f"El año {actual} no es bisiesto")

#

temperatura = float(input("ingrese la temperatura actual:"))
if temperatura < 18:
    print("hace frio")
else:
    print("hace calor")
