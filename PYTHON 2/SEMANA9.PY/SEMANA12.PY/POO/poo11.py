from dataclasses import dataclass

@dataclass
class Estudiante:
    nombre: str
    edad: int
    carrera:str
    promedio:float

    def mostrar(self):
        print("="*30)
        print("     ESTUDIANTE    ")
        print("="*30)
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Carrera: {self.carrera}")
        print(f"Promedio: {self.promedio}")
#crear datos
estudiante1=Estudiante("Hans", 20, "Ingenieria", 9.9)

#mostrar datos
estudiante1.mostrar()