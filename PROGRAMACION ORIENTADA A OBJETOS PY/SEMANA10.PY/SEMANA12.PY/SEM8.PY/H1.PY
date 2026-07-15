class persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self):
        print("Nombre:", self.nombre)

class estudiante(persona):
    pass

e1 = estudiante("Juan")
e1.mostrar()