class Estudiante:
    def __init__(self, nombre, n1, n2, n3):
        self.nombre = nombre
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3

    def promedio(self):
        return (self.n1 + self.n2 + self.n3) / 3

    def mostrar(self):
        print("Estudiante: %s - Promedio: %.2f" % (self.nombre, self.promedio()))


# ingreso de datos
nombre = input("Nombre: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

e = Estudiante(nombre, n1, n2, n3)
e.mostrar()