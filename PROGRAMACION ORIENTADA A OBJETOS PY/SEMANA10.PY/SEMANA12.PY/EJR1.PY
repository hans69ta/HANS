# class persona:
#     def __init__(self, nombre, edad):
#         self._nombre = nombre
#         self._edad = edad

# p1 = persona("Gustsvo", 25 )

# print(p1._nombre)
# print(p1._edad)

class persona:
    def __init__(self):
        self.__edad = 0

    def get_edad(self):
        return self.__edad

    def set_edad(self, edad):
        self.__edad = edad

pers1 = persona()
pers1.set_edad(18)
print(pers1.get_edad())