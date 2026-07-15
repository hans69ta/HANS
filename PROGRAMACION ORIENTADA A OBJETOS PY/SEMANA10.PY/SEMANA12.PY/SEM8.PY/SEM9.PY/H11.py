class empleado:
    def __init__(self, nombre, venta):
        self.nombre = nombre
        self.venta = venta

lis_empleados = []

for i in range(2):
    e = input("Ingrese el nombre del empleado: ")
    m = float(input("Ingrese el monto de ventas: "))

    hn = empleado(e, m)
    lis_empleados.append(hn)

print("\nLISTA DE EMPLEADOS")

for e in lis_empleados:
    if e.venta >= 1000 and e.venta < 2000:
        bono = 100
    elif e.venta >= 2000:
        bono = 200
    else:
        bono = 0

    vfinal = e.venta + bono
    
    print("\nEmpleado:", e.nombre, "Ventas:", e.venta, "Bono:", bono, "Total a Recibir:", vfinal)
