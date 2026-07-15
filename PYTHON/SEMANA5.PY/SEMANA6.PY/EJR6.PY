#NOTAS DE PROMEDIO DE ALUMNOS

while True:
    desea = input("Desea hallar el promedio? (SI/NO): ").strip().upper()
    
    if desea == "NO":
        print("Programa finalizado.")
        break

    nombre = input("Ingrese nombre del Alumno: ")

    nota1 = float(input("Ingrese Nota1: "))
    nota2 = float(input("Ingrese Nota2: "))
    nota3 = float(input("Ingrese Nota3: "))

    promedio = (nota1 + nota2 + nota3) / 3

    print("=========================================")
    print(f"El promedio del alumno es: {promedio:.1f}")

    if promedio >= 13:
        print(f"El alumno {nombre} está APROBADO")
    else:
        print(f"El alumno {nombre} está DESAPROBADO")
    print("=========================================")


