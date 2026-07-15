import os
os.system("cls")

# Programa para calcular los días de vacaciones de un empleado

def calcular_vacaciones(clave, años):
    if clave == 1:  # Atención al cliente
        if años == 1:
            return 6
        elif 2 <= años <= 6:
            return 14
        elif años >= 7:
            return 20
    elif clave == 2:  # Logística
        if años == 1:
            return 7
        elif 2 <= años <= 6:
            return 15
        elif años >= 7:
            return 22
    elif clave == 3:  # Gerencia
        if años == 1:
            return 10
        elif 2 <= años <= 6:
            return 20
        elif años >= 7:
            return 30
    else:
        return None


# --- Entrada de datos con control de errores ---
while True:
    nombre = input("Ingrese el nombre del empleado: ")
    if nombre.replace(" ", "").isalpha():
        break
    else:
        print("Error: el nombre solo debe contener letras. Intente de nuevo.")

while True:
    try:
        clave = int(input("Ingrese la clave del departamento (1, 2 o 3): "))
        if clave in (1, 2, 3):
            break
        else:
            print(" Error: la clave debe ser 1, 2 o 3.")
    except ValueError:
        print(" Error: debe ingresar un número entero.")

while True:
    try:
        años = int(input("Ingrese los años de servicio del empleado: "))
        if años >= 0:
            break
        else:
            print(" Error: los años no pueden ser negativos.")
    except ValueError:
        print(" Error: debe ingresar un número entero.")

# --- Cálculo ---
vacaciones = calcular_vacaciones(clave, años)

# --- Salida ---
if vacaciones is not None:
    print(f"El empleado {nombre} (departamento clave {clave}) tiene derecho a {vacaciones} días de vacaciones.")
else:
    print(" Clave de departamento no válida.")
