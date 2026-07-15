class persona:
    def __init__(self,nombre,celular):
        self.nombre = nombre 
        self.celular = celular

class docente(persona):
    pass

class alumno(persona):
    pass

i = input("Ingrese el nombre del alumno: ")
i2 = float(input("Ingrese el celular del alumno: "))

n3 = input("Ingrese el nombre del docente: ")
n4 = float(input("Ingrese el celular del docente: "))

a = alumno(i,i2)
d = docente(n3,n4)

print("\n=======DATOS DE PERSONAS=======")
print("Alumno:", i)
print("celular:",i2 )
print("\nDocente:",n3)
print("Celular:",n4)

