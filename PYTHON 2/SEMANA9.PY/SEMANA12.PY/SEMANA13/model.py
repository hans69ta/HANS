from util import *
#inicar variables
codigo=[]
nombre=[]
curso=[]
nota=[]

# funcion menu
def menu():
    print("""
    ===========================
    Administración de Alumnos
    ===========================
    1.- Adicionar
    2.- Listar
    3.- Actualizar
    4.- Eliminar
    5.- Aprobados
    6.- Consulta
    7.- fin
    """)

#  funcion opciones
def opciones(op):
    if op==ADICIONAR:
        adicionar()
    elif op==LISTAR:
        listar()
    elif op==ACTUALIZAR:
        actualizar()
    elif op==ELIMINAR:
        eliminar()
    elif op==APROBADO:
        aprobados()
    elif op==CONSULTAR:
        consultar()

#FUNCIONES DE MANTENIMIENTO 
def adicionar():
    cod=input('codigo: ')
    nom=input('nombre: ')
    cur=input('curso: ')
    nt=float(input('nota: '))
    codigo.append(cod)
    nombre.append(nom)
    curso.append(cur)
    nota.append(nt)

def listar():
    print("+--------------------------------------+")
    print("|CODIGO   |NOMBRE   |CURSO   |NOTA|   ")
    print("+--------------------------------------+")
    for n in range(len(codigo)):
        print("|{:<7}|{:<20}|{:<15}|{:>5.2f}".format(codigo[n],nombre[n],curso[n],nota[n]))
        print("+--------------------------------------+")
        
def actualizar():
    sw=False
    cod=input('codigo a buscar: ')
    for n in range(len(codigo)):
        if codigo[n]==cod:
            nota[n]=float(input('ingresa nueva nota: '))   # FIX
            sw=True
            break
    if sw:
        print('nota actualizada')
    else:
        print('alumno no existe')

def eliminar():
    sw=False
    cod=input('codigo a buscar: ')
    for n in range(len(codigo)):
        if codigo[n]==cod:
            del codigo[n]
            del nombre[n]
            del curso[n]
            del nota[n]
            sw=True
            break
    if sw:
        print('alumno fue eliminado')
    else:
        print('alumno no existe')

def aprobados():
    print("+--------------------------------------+")
    print("|CODIGO   |NOMBRE   |CURSO   |NOTA|   ") 
    print("+--------------------------------------+")
    for n in range(len(codigo)):
        if nota[n]>=14:
            print("|{:<7}|{:<20}|{:<15}|{:>5.2f}".format(codigo[n],nombre[n],curso[n],nota[n]))
            print("+--------------------------------------+")
            
def validaNota(nota):
    if nota>=14:
        return 'APROBADO'
    elif nota>=10:
        return 'SUSTITORIO'
    else:
        return 'DESAPROBADO'    

def consultar():
    sw=False
    cod=input('codigo a buscar: ')
    for n in range(len(codigo)):
        if codigo[n]==cod:
            estado=validaNota(nota[n])
            print('Boleta de notas del alumno')
            print(f'Codigo: {codigo[n]}')
            print(f'Nombre: {nombre[n]}')
            print(f'Curso: {curso[n]}')
            print(f'Nota: {nota[n]}')
            print(f'Estado: {estado}')
            sw=True
            break
    if not sw:
        print('alumno no existe')

def principal():
    op=0
    while op!=SALIR:
        menu()
        op=int(input('Ingrese opcion: '))
        opciones(op)
    print('Fin del programa...')
