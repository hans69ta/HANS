#funcion
def retornar_superficie(lado):
    sup=lado*lado
    return sup

#bloque principal del programa

va=int(input("ingrese el valor del lado del cuadrado:"))
superficie=retornar_superficie(va)
print("la superficie del cuadrado es:",superficie)