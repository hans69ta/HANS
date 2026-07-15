# Realizar un funcion que se llame f_sqrt tenga como parametro un numero real
import math
# from math import * # Esta línea no es necesaria si se usa 'math.sqrt()'

# Programa con la funcion que calcula la raiz cuadrada
# -----------------------------------------------------

# Zona de definicion de funciones

def f_sqrt(x):
    # Funcion que calcula la raiz cuadrada de x usando el operador **
    y = x ** (1/2)
    return y

def raizcuadrada(x):
    # Funcion que calcula la raiz cuadrada de x usando la libreria math
    y = math.sqrt(x)
    return y

# Zona de aplicaciones de las funciones
# ------------------------------------

a = float(input("Ingrese un numero:"))
b = f_sqrt(a)
print("La raiz cuadrada de", a, "es", b)

c = raizcuadrada(a)
print("La raiz cuadrada de", a, "es", c)