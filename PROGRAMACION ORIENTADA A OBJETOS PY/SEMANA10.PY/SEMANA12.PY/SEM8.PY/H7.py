class empleado:
    def __init__(self, nombre , sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

class administrador(empleado):
    pass

class vendedor(empleado):
    pass

n_d = input("ingrese nombre del administrador: ")
s_d = float(input("ingrese sueldo del administrador: "))

n_v = input("ingrese nombre del vendedor: ")
s_v = float(input("ingrese sueldo del vendedor: "))

a1 = administrador(n_d,s_d)
v1 = vendedor(n_v,s_v)

print("\n======EMPLEADOS======")
print("Administrador: ",a1.nombre)
print("sueldo: ",v1.nombre)

print("\nVendedor:",v1.sueldo)
print("sueldo: ",v1.sueldo)
