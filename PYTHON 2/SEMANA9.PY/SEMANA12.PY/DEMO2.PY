import os
os.system("cls")

#funcion
def mostrar_mensaje(mensaje):
    print("****************************")
    print(mensaje)
    print("****************************")

def carga_suma():
    valor1 = int(input("ingrese el primer valor:"))
    valor2 = int(input("ingrese el segundo valor:"))
    suma= valor1 + valor2
    print("la suma de los dos numeros es:",suma)

#programa principal
mostrar_mensaje("EL PROGRAMA CALCULA LA SUMA DE LOS VALORES INGRESADOS POR EL USUARIO.") 
carga_suma()
mostrar_mensaje("GRACIAS POR UTILIZAR ESTE PROGRAMA.")
    