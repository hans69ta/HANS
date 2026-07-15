class estudiante:
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

lista_estu = []

for i in range(2):
    n = input("Ingrese el nombre: ")
    n1 = float(input("Ingrese la nota 1: "))
    n2 = float(input("Ingrese la nota 2: "))

    va = estudiante(n, n1, n2)
    lista_estu.append(va)

print("\nLISTA DE ESTUDIANTES")

mejor_pro = 0
mejor_est = ""

for e in lista_estu:
    promedio = (e.nota1 + e.nota2) / 2

    if promedio >= 11:
        estado = "Aprobado"
    else:
        estado = "Desaprobado"
    
    print("\nEstudiante:", e.nombre, "\nNota 1:", "\nPromedio:", promedio, "\nEstado:", estado)

    if promedio > mejor_pro:
        mejor_pro = promedio
        mejor_est = e.nombre

print("\n ESTUDIANTE CON MAYOR PROMEDIO")
print("Nombre:", mejor_est, "Promedio:", mejor_pro)