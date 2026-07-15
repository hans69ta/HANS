import os
os.system("cls")

auto = {
    "marca": "ford",
    "modelo": "mustang",
    "año": 1964,
    "colores": ["rojo", "azul", "negro"]
}

for llaves in auto:
    print(f"{llaves}")

print()

for llaves in auto.keys():
    print(f"{llaves}")

print()

for valores in auto.values():
    print(f"{valores}")

print()

for llaves, valores in auto.items():
    print(f"{llaves}: {valores}")
