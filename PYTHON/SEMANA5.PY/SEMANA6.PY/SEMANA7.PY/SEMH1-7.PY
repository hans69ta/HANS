import os
os.system("cls")

#ejercicio 1
suma=0
while True:
    entrada=input("ingrese un numero (o 'fin para terminar):")
    if entrada.lower()=='fin':
        break
    try:
        numero=float(entrada)
        suma+=numero
    except ValueError:
        print("error: debe de ingresar un numero valido.")

print(f"la suma de los numeros ingresados es: {suma}")
print("---------------------------")
# ejercicio 2
def divicion(a,b):
    try:
        result=a/b
    except ZeroDivisionError:
        print("¡no se puede dividir por cero!")   
    else:
        print(result) 
divicion(1,5)

print("---------------------------")
#ejercicio 3
try:
    d = 2 + "hola"
except Exception as ex:
    print("ha habido una excepción", type(ex))

print("---------------------------")
#ejercicio 4
try:
    x= 2/0
except:
    print("entra en finally, se ejecuta el bloque finally")

print("---------------------------")

#ejercicio 5
try:
    x=0/2
except:
    print("entra en except, a ocurrido un error.")
finally:
    print("entra en finally, se ejecuta el bloque finally.")
print("---------------------------")

#ejercicio 6
try:
    print("hols")
except SyntaxError:
    print("hay un error de sintaxis.")

print("---------------------------")

#ejercicio 7
try:
    f = 
    open("C:\\Users\\HANS\\Downloads\\archivoejemplo.txt", "w")
    f.write("linea de prueba dentro del archivo.")
except TypeError:
    print("algo pasó al intentar abrir el archivo.")
finally:
    f.close()
