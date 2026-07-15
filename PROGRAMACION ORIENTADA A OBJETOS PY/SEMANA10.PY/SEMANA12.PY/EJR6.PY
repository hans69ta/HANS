class RegistroNotas:
    def __init__(self):
        self.__nota = 0

    def set_nota(self, nota):
        if nota >= 0 and nota <= 20:
            self.__nota = nota
        else:
            print("nota incorrecta ")

    def get_nota(self):
        return self.__nota

registro = RegistroNotas()

try:
    n = int(input("ingrese nota del alumno: "))
    registro.set_nota(n)
    print("nota registrada:", registro.get_nota())

except:
    print("error en el ingreso")