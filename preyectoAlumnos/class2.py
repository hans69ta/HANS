#model.py
from class1 import *

ADICIONAR = 1
LISTAR = 2
ACTUALIZAR = 3
ELIMINAR = 4
APROBADO = 5
CONSULTAR = 6
SALIR = 7
codigo=[]
nombre=[]
curso=[]
nota=[]
def menu():
    print("""
=========================
Administración de Alumnos
=========================
1.- Adicionar
2.- Listar
3.- Actualizar
4.- Eliminar
5.- Aprobados
6.- Consulta
7.- Fin
""")

def opciones(op):
    if op == ADICIONAR:
        adicionar()
    elif op == LISTAR:
        listar()
    elif op == ACTUALIZAR:
        actualizar()
    elif op == ELIMINAR:
        eliminar()
    elif op == APROBADO:
        aprobado()
    elif op == CONSULTAR:
        consultar()
    elif op != SALIR:
        print("Opción inválida. Intente de nuevo.")
def adicionar():
    cod = input('codigo: ')
    nom = input('Nombre: ')
    cur = input('Curso: ')
    try:
        nt = float(input('Nota: '))
    except ValueError:
        print("Error: La nota debe ser un número.")
        return 

    codigo.append(cod)
    nombre.append(nom)
    curso.append(cur)
    nota.append(nt)
    print("Alumno añadido con éxito.")

def listar():
    print("-" * 55) 
    print("|{:^7}|{:^20}|{:^15}|{:^8}|".format("CODIGO", "NOMBRE", "CURSO", "NOTA"))
    print("-" * 55)
    if not codigo:
        print("|{:^53}|".format("No hay alumnos registrados"))
    else:
        for n in range(len(codigo)):
            print("|{:<7}|{:<20}|{:<15}|{:>8.2f}|".format(codigo[n], nombre[n], curso[n], nota[n]))
    print("-" * 55)

def actualizar():
    sw = False
    cod = input('codigo a buscar: ')
    for n in range(len(codigo)):
        if codigo[n] == cod:
            try:
                nota[n] = float(input("Ingrese nueva nota: "))
                sw = True
                break
            except ValueError:
                print("Error: La nota debe ser un número.")
                return 

    if sw:
        print('Nota fue actualizada...')
    else:
        print('Alumno no existe...')

def eliminar():
    sw = False
    cod = input('codigo a buscar: ')
    for n in range(len(codigo) - 1, -1, -1):
        if codigo[n] == cod:
            del codigo[n]
            del nombre[n]
            del curso[n]
            del nota[n]
            sw = True
            break
    
    if sw:
        print('Alumno fue eliminado...')
    else:
        print('Alumno no existe...')

def aprobado():
    print("-" * 55)
    print("|{:^7}|{:^20}|{:^15}|{:^8}|".format("CODIGO", "NOMBRE", "CURSO", "NOTA"))
    print("-" * 55)
    encontrados = False
    for n in range(len(codigo)):
        if nota[n] >= 14:
            print("|{:<7}|{:<20}|{:<15}|{:>8.2f}|".format(codigo[n], nombre[n], curso[n], nota[n]))
            encontrados = True
    if not encontrados:
        print("|{:^53}|".format("No hay alumnos aprobados"))
    print("-" * 55)

def validaNota(nota):
    if nota >= 14:
        estado = "Aprobado"
    elif nota >= 10 and nota < 14:
        estado = "Sustitorio"
    else:
        estado = "Desaprobado"
    return estado

def consultar():
    sw = False
    cod = input('codigo a buscar: ')
    for n in range(len(codigo)):
        if codigo[n] == cod:
            estado = validaNota(nota[n])
            print('\n--- Boleta de notas del alumno ---')
            print(f'Codigo: {codigo[n]}')
            print(f'Nombre: {nombre[n]}')
            print(f'Curso: {curso[n]}')
            print(f'Nota: {nota[n]:.2f}')
            print(f'Estado: {estado}')
            print('----------------------------------\n')
            sw = True
            break
    
    if sw:
        pass
    else:
        print('Alumno no existe...')


def principal():
    op = 0
    while op != SALIR:
        menu()
        try:
            op = int(input('Ingrese opcion: '))
        except ValueError:
            print("Entrada inválida. Ingrese un número de opción.")
            op = 0 
            continue
        
        opciones(op)
        
    print('Fin de programa...')

if __name__ == "_main_":
    principal()
