class rectangulo :
    def __init__(self,base,altura):
        self.base=base
        self.altura=altura
    
    def calcular(self):
        cal=self.base * self.altura
        print("El area del rectangulo es:",cal)

i= float (input(" ingrese la base:"))
l= float (input(" ingrese la altura:"))
    
tk=rectangulo( i,l)
tk.calcular()
        