#atributo clases
class Perro:
    especie = "canis lupus familiaris"

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
 # método de instancia
    def descripcion(self):
        return f"El perro se llama {self.nombre} y tiene {self.edad} años"
 # otro método de instancia
    def ladrar(self, sonido):
        return f"{self.nombre} dice {sonido}"
# --- Imprimir todo ---
mi_perro = Perro("Firulais", 3)
print(f"Especie: {mi_perro.especie}")
print(mi_perro.descripcion())
print(mi_perro.ladrar("guau guau"))
