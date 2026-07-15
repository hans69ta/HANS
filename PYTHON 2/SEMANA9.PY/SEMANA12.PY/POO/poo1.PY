class persona:
    pass

# inicializacion de valores
nombre = ''
celular = ''

def salida(nombre, celular):
    print(nombre)
    print(celular)

# creacion del objeto 
odjeto = persona()

# atributos
odjeto.nombre = 'Hans'
odjeto.celular = '925 255 544'

# imprimiendo
print(odjeto.nombre)
print(odjeto.celular)
salida(odjeto.nombre, odjeto.celular)

