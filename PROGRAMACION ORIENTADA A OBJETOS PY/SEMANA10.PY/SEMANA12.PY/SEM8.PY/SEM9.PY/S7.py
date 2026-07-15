class estudiante:
    def __init__(self, nombre, carrera):
        self.nombre = nombre
        self.carrera = carrera

e1 = estudiante("Juan", "sistemas")
e2 = estudiante("Ana","contabilidad")

estudiante = [e1, e2]

buscar = input("Ingrese nombre:")    

for e in estudiante:
    if e.nombre == buscar:
        print("Encontrado:", e.nombre ,"del programa:" , e.carrera)