class Videojuego:
    def __init__(self, nombre, puntaje):
        self.nombre = nombre
        self.puntaje = puntaje

    def aumentar(self, puntos):
        self.puntaje += puntos

    def mostrar(self):
        print("Juego:", self.nombre, " Puntaje:", self.puntaje)


# uso
nombre = input("Ingrese nombre del juego: ")
puntaje = int(input("Ingrese puntaje inicial: "))

juego = Videojuego(nombre, puntaje)
juego.aumentar(10)  
juego.mostrar()