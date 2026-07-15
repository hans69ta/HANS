#ejercicio 1    
n=int(input("ingrese numero 1:"))
m=int(input("ingrese numero 2:"))
o=input("ingrese operacion(+,-,*,/):")
def resta(n,m):
    return n-m
def suma (n,m):
    return n+m
def multiplicaion(n,m):
    return n*m
def divicion(n,m):
    return n/m

print(("el resultado de la resta es:",resta(n,m)))
print(("el resultado de la suma es:",suma(n,m)))
print(("el resultado de la multiplicacion es:",multiplicaion(n,m)))
print(("el resultado de la divicion es:",divicion(n,m)))

 #ejercicio 2
 def calculadora(eperacion,a,b)
    if eperacion=="+":
        return suma(a,b)
    elif eperacion=="-":
        return resta(a,b)
    elif eperacion=="*":
        return multiplicaion(a,b)
    elif eperacion=="/":
        return divicion(a,b)
    else:
        return("operacion no valida")
operacion=input("ingrese operacion(+,-,*,/):")
a=int(input("ingrese numero 1:"))
b=int(input("ingrese numero 2:"))
resultado=calculadora(operacion,a,b)
print("el resultado es:",resultado)