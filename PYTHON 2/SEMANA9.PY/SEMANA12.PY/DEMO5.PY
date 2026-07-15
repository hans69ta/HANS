# FUNCION PARA PARAMETRO COMO LISTA

def sumar(v1,v2,*lista):
    print(lista)
    suma=v1+v2
    for i in range(len(lista)):
        suma=suma+lista[i]
    return suma

#bloque principal

print("la suma de 1+2")
print(sumar(1,2))
print("la suma de 1+2+3+4")
print(sumar(1,2,3,4))
print("la suma de 1+2+3+4+5")
print(sumar(1,2,3,4,5))
