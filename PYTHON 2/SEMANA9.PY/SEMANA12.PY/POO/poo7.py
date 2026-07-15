class robot:
    def __init__(self, nombre, color, altura, peso, armas):
        self.nombre = nombre
        self.color = color
        self.altura = altura
        self.peso = peso
        self.armas = armas 
    
    def girar(self):
        print("El robot está girando")
    
    def puede_disparar(self):
        return self.armas
    
    def ataque(self):
        if self.puede_disparar() == True:
            print("El robot está atacando")
        else:
            print("El robot no puede atacar")

print("="*30)
print("\tPRIMER ROBOT")
print("="*30)

robot1 = robot("OPTIMUS PRIME", "blue", 10, 100, True)
robot1.girar()
robot1.ataque()

print("="*30)
