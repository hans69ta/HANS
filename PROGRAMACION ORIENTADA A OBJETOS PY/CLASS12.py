datos ={
    "nombre" : "carola",
    "apellido":"la madrid"
}

def detalles():
    print("la estudiante es %s y su  apellido es %s" %(datos["nombre"],datos["apellido"]))

detalles()

print("==================================")

class Lenguaje:
    def __init__(self, nombre, año):
        self.nombre = nombre
        self.año = año

    def describir(self):
        print("El candidato %s nació en el año %s" % (self.nombre, self.año))


candidato = Lenguaje("Acuña", "1950")
candidato.describir()