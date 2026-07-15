#se necesita conocer el numero de cajas de ceramicas
X = float(input("ingrese el largo de la habitacion en metros:"))
y = float(input("ingrese el ancho de la habitacion en metros:"))
lado_ceramica = 0.40
area_habitacion = X * y
area_ceramica_necesario = lado_ceramica **2
num_ceramicas = area_habitacion / area_ceramica_necesario
import math
num_cajas = math.ceil(num_ceramicas)
print(f"el numero de cajas enteras en venta son:", num_cajas)
