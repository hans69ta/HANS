import datetime
hoy = datetime.datetime.now()

class persona:
    pass

def ficha_estudiante():
    print("*"*30)
    print("     FICHA DE ESTUDIANTE    ")
    print("*"*30)

    # crear objeto
    odjeto = persona()

    # atributos del objeto
    odjeto.codigo = "APST01"
    odjeto.nombre = "Hans"
    odjeto.apellido_pa = "Templadera"
    odjeto.apellido_ma = "Aquino"
    odjeto.anio_ingreso = hoy.year

    # mostrando datos
    print("Código del estudiante:", odjeto.codigo)
    print("Nombre:", odjeto.nombre)
    print("Apellido paterno:", odjeto.apellido_pa)
    print("Apellido materno:", odjeto.apellido_ma)
    print("Año de ingreso:", odjeto.anio_ingreso)
    print("*"*30)

# llamada
ficha_estudiante()
