import os
os.system("cls")

auto = {
    "marca": "ford",
    "modelo": "mustang",
    "año": 1964,
    "colores": ["rojo", "azul", "negro"]
}
auto["cilindrada"]=3000
print(auto)
auto["cilindrada"] = 2000
print(auto)
auto["colores"][1]="azul perlado"
print(auto)

print("-------------------------------")

auto = {
    "marca": "ford",
    "modelo": "mustang",
    "año": 1964,
    "colores": ["rojo", "azul", "negro"]
}
lista1 = list(auto.keys())
print(lista1)

print("-------------------------------")

auto = {
    "marca": "ford",
    "modelo": "mustang",
    "año": 1964,
    "colores": ["rojo", "azul", "negro"]
}
lista3   = list(auto.items())
print(lista3)
