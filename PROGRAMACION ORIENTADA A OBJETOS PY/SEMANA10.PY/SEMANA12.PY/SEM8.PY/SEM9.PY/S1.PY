class animal:
    def sonido(self):
        print("El animal emite un sonido")

class perro(animal):
    def sonido(self):
        print("Guau guau")

class gato:
    def sonido(self):
        print("Miau miau")

p1 = perro()
p1.sonido()

g1 = gato()
g1.sonido()


