from datetime import datetime

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo

class Prestamo:
    def __init__(self, usuario, libro, fecha):
        self.usuario = usuario
        self.libro = libro
        self.fecha = fecha

    def mostrar_detalle(self):
        print("\n-------BIBLIOTECA IESTO-------")
        print("Nombre de Estudiante:", self.usuario.nombre)
        print("Nombre de Titulo:", self.libro.titulo)
        print("Fecha de Prestamos:", self.fecha.strftime("%d/%m/%Y"))

estudiante_nom = input("Ingrese el nombre del estudiante: ")
libro_nom = input("Ingrese el nombre del libro: ")

fecha_auto = datetime.now()

u1 = Usuario(estudiante_nom)
l1 = Libro(libro_nom)
p1 = Prestamo(u1, l1, fecha_auto)

p1.mostrar_detalle()