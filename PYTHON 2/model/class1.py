# Definición de la clase
class Perro:
    especie = "Canis lupus familiaris"
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def descripcion(self):
        return f"{self.nombre} tiene {self.edad} años"

    def ladrar(self, sonido):
        return f"{self.nombre} dice {sonido}"
# Creación del objeto
perro1 = Perro("Fatiga", 12)

print(perro1.descripcion())
print(perro1.ladrar("Guau guau"))
print(perro1.ladrar("Aquí me pongo a cantar, al compás de la viñueta..."))
