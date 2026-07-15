class animal:
    def sonido(self):
        print("El animal emite un sonido")

class perro(animal):
    def sonido(self):
        super().sonido()
        print("El perro: guau guau")

p1 = perro()
p1.sonido()