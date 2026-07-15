class estudiante:
    def __init__(self, nombre, n1, n2, n3):
        self.nombre = nombre
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3

    def m (n1, n2, n3, pro):
        sum=n1+n2+n3
        pro=sum/3

    def mostrar_to(nombre, pro):
        print("Su nombre es", nombre, "su promedio es:", pro)

    nombre=int(input("ingrese su nombre: "))
    n1=float(input("ingrese nota1:"))
    n2=float(input("ingrese nota2:"))
    n3=float(input("ingrese nota3:"))

    exp= (nombre, n1, n2, n3)
    exp.mostrar_to()