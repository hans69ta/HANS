# Inicialización BOLETO DE COMIDA
cliente = ""
fecha = ""
eleccion = ""
cantidad = 0
precio_hamburguesa = 25
precio_wok = 30
total = 0

# Ingresar datos
cliente = input("Ingrese su nombre: ")
fecha = input("Ingrese la fecha (ejm: 01/01/2025): ")
print("¿Qué prefieres para comer?")
print("1. Hamburguesa (Precio: S/25)")
print("2. Comida china (wok) (Precio: S/30)")
print("3. Ambos (una hamburguesa y un wok: S/55)")
option = int(input("Ingrese su opción (1, 2 o 3): "))
cantidad = int(input("Ingrese la cantidad: "))

# Proceso
if option == 1:
    eleccion = "Hamburguesas"
    total = precio_hamburguesa * cantidad
elif option == 2:
    eleccion = "Woks chinos"
    total = precio_wok * cantidad
elif option == 3:
    eleccion = "1 Hamburguesa y 1 Wok"
    total = (precio_hamburguesa + precio_wok) * cantidad
else:
    eleccion = "Opción inválida"
    total = 0

# Salida
print("\n" + "*" * 10)
print("BOLETO DE COMIDA")
print("*" * 10)
print(f'Cliente: {cliente}')
print(f'Fecha: {fecha}')
print(f'Elección: {eleccion}')
print(f'Cantidad: {cantidad}')
print(f'Total a pagar: S/ {total:.2f}')
print("*" * 10)

 