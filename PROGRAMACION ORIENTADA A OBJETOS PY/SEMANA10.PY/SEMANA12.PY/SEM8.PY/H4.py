class persona:
    def __init__(self, nombre):
        self.nombre = nombre

class alumno(persona):
    pass


in1 = input ("Ingrese el nombre del alumno: ")
in2 = input ("Ingrese la carrera: ")

l = alumno(in1)

print("El alumno es: ",l.nombre)
print("La carrera es: ",in2)