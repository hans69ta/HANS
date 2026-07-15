import os
os.system("cls")

# Sistema de Vacaciones para Empleados de Rappi
print("=== Sistema de Vacaciones Rappi ===")

nombre = input("Nombre del empleado: ")
if not nombre.replace(" ", "").isalpha():
    print(" Error: el nombre solo debe tener letras.")
    exit()

print("Departamentos: 1=Cliente, 2=Logística, 3=Gerencia")
clave = input("Ingrese la clave del departamento: ")
if clave not in ("1", "2", "3"):
    print(" Error: clave no válida.")
    exit()

try:
    años = int(input("Años de servicio: "))
except ValueError:
    print(" Error: ingrese un número válido.")
    exit()

if clave == "1":
    dias = 6 if años == 1 else 14 if años < 7 else 20
    dep = "Atención al Cliente"
elif clave == "2":
    dias = 7 if años == 1 else 15 if años < 7 else 22
    dep = "Logística"
else:
    dias = 10 if años == 1 else 20 if años < 7 else 30
    dep = "Gerencia"
print("===================================")
print(f"\nEmpleado: {nombre}")
print(f"Departamento: {dep}")
print(f"Años de servicio: {años}")
print(f" Días de vacaciones: {dias}")
print("===================================")