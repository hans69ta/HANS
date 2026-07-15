#funcion con argumentos nombrados

def calcular_sueldo(nombre, costoHora, cantidadHoras):
    sueldo = costoHora * cantidadHoras
    print(nombre, "trabajo", cantidadHoras, "y cobra un sueldo de", sueldo)

#bloque principal 

calcular_sueldo("Hans", 10, 120)
calcular_sueldo(costoHora=12, cantidadHoras=40, nombre="Hans")
calcular_sueldo(cantidadHoras=90, nombre="hans", costoHora=7)

