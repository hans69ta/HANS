import os
os.system("cls")

boleto = {}
boleto["numero"] = input("Ingrese número de boleta: ")
boleto["usuario"] = input("Ingrese nombre del usuario: ")
boleto["direccion"] = input("Ingrese dirección: ")
boleto["telefono"] = input("Ingrese teléfono: ")

productos = []
cantidad = int(input("¿Cuántos productos desea registrar?: "))

for i in range(cantidad):
    print("Producto", i + 1)
    descripcion = input("Descripción: ")
    importe = float(input("Importe: "))
    productos.append({"descripcion": descripcion, "importe": importe})

os.system("cls")
print("Boleta N°:", boleto["numero"])
print("Usuario:", boleto["usuario"])
print("Dirección:", boleto["direccion"])
print("Teléfono:", boleto["telefono"])
print("----------------------------------")
print("No.\tDescripción\tImporte")

total = 0
for i, producto in enumerate(productos, start=1):
    print(f"{i}\t{producto['descripcion']}\t\tS/ {producto['importe']:.2f}")
    total += producto["importe"]

print("----------------------------------")
print(f"Total:\t\t\tS/ {total:.2f}")
print("----------------------------------")

while True:
    repetir = input("¿Desea registrar otra boleta? (s/n): ").lower()
    if repetir == 's':
        os.system("cls")
        exec(open(__file__).read())
        break
    elif repetir == 'n':
        print("Gracias por usar el sistema.")
        break
    else:
        print("Opción no válida, intente nuevamente.")

