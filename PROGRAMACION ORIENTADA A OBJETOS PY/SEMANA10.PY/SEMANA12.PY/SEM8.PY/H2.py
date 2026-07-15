class persona:
    def __init__(self, nombre):
        self.nombre = nombre

class docente(persona):
    pass

nombre = input("Ingrese su nombre: ")
d1 = docente("carlos")
print(d1.nombre)