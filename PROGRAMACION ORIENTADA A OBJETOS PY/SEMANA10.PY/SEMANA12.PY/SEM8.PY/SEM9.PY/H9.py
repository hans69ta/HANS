class estufiante:
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
    
lista_estudiantes = []

for i in range(2):
    nomb = input("ingrese el nombre del estudiante: ")
    n1 = float(input("ingrese la nota 1: "))
    n2 = float(input("ingrese la nota 2: "))
    
    variable = estufiante(nomb, n1, n2)
    lista_estudiantes.append(variable)

print("\nLISTA DE ESTUDIANTE")

for e in lista_estudiantes:
    promedio = (e.nota1 + e.nota2) / 2
    if promedio >= 11:
        estado = "Aprobado"
    else:
        estado = "desaprobado"
    
    print("Nombre:", e.nombre, "Nota1:", e.nota1, "Nota2:", e.nota2, "Promedio:", promedio, "Estado:", estado)
