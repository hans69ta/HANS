import os
os.system("cls")

import math

# Función para calcular la altura
def calcular_altura(v0, t, g=9.8):
    y = v0 * t - 0.5 * g * t**2
    return y

def calcular_tiempos(v0, y, g=9.8):
    discriminante = v0**2 - 2 * g * y

    if discriminante < 0:
        return None  
    else:
        t1 = (v0 - math.sqrt(discriminante)) / g
        t2 = (v0 + math.sqrt(discriminante)) / g
        return t1, t2

print("=== Movimiento vertical de una bola ===")
v0 = float(input("Ingrese la velocidad inicial (m/s): "))
t = float(input("Ingrese el tiempo (s): "))

altura = calcular_altura(v0, t)
print(f"\nAltura alcanzada: {altura:.2f} metros")

y = float(input("\nIngrese una altura para calcular los tiempos: "))
resultados = calcular_tiempos(v0, y)

if resultados:
    print(f"t1 = {resultados[0]:.2f} s")
    print(f"t2 = {resultados[1]:.2f} s")
else:
    print("No hay solución real (la altura ingresada es mayor a la máxima alcanzada).")
