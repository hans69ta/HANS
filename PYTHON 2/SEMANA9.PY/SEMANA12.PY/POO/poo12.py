from dataclasses import dataclass
@dataclass
class libro:
    titulo:str
    autor:str
    año:int
    genero:str

    def mostrar_boleta(self):
        print("="*30)
        print("   BOLETA DE LIBRO   ")
        print("="*30)
        print(f"TÍTULO: {self.titulo}")
        print(f"AUTOR: {self.autor}")
        print(f"AÑO: {self.año}")
        print(f"GENERO: {self.genero}")
        print("="*30)

libro1=libro("el anuel","hans",2025,"canciones")
    
libro1.mostrar_boleta()