import os
os.system("cls")

alumnos = {
    "alumno1": {"fundamentos en programacion": 13, "OOP": 18},
    "alumno2": {"fundamentos en programacion": 14, "OOP": 15},
    "alumno3": {"fundamentos en programacion": 15, "OOP": 19}
}
print(alumnos)
alumnos.pop("alumno2")
print()
print(alumnos)
print()
reg_auxi = {
     "alumno1": {"fundamentos en programacion": 14, "OOP": 17},
    "alumno2": {"fundamentos en programacion": 17, "OOP": 13.5},
}
alumnos.update(reg_auxi)
print(alumnos)