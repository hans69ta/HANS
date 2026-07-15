class estudiante:
    def __init__(self, nombre, n1, n2, n3):
        self.nombre = nombre
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3

    def m(self):
        sum = self.n1 + self.n2 + self.n3
        pro = sum / 3
        return pro

    def mostrar_to(self):
        print("Su nombre es", self.nombre, "su promedio es:", self.m())


nombre = input("ingrese su nombre: ")
n1 = float(input("ingrese nota1:"))
n2 = float(input("ingrese nota2:"))
n3 = float(input("ingrese nota3:"))

exp = estudiante(nombre, n1, n2, n3)
exp.mostrar_to()