class estudiante:
    def __init__(self, nombre , sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def sul_incr(self):
        hn=self.sueldo * 1.10
        print("Tu sueldo es:", hn)
    
name= input("ingrese su nombre:")
sue=float(input("ingrese su sueldo:"))

br= estudiante (name , sue)
br.sul_incr()