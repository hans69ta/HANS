import os
os.system("cls")

texto="""
el payaso corrio detras del coche y el coche se metio en la tienda y la tienda cayo sobre el payaso y el coche
"""
recuento=dict()
palabras=texto.split()
print("palabras:", palabras)
print("\nContando:",palabras)
for palabra in palabras:
    recuento[palabra]=recuento.get(palabra,0)+1
print('recuento', recuento)

print('-------------------------------')

alumnos = {
    "alumno1": {"fundamentos en programacion": 13, "OOP": 18},
    "alumno2": {"fundamentos en programacion": 14, "OOP": 15},
    "alumno3": {"fundamentos en programacion": 15, "OOP": 19}
}

print(alumnos)

print('-------------------------------')
alumnos = {
    "alumno1": {"fundamentos en programacion": 13, "OOP": 18},
    "alumno2": {"fundamentos en programacion": 14, "OOP": 15},
    "alumno3": {"fundamentos en programacion": 15, "OOP": 19}
}
print(alumnos)
alumnos.pop("alumno2")
print(alumnos)