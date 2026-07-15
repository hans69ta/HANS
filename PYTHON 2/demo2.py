#boleta electronica
import os
os.system("cls")
def boleta_panperu():
    print("=== Boleta Electrónica - PANPERU ===")
    
    cliente = input("Ingrese el nombre del cliente: ")
    dni = input("Ingrese el DNI (8 dígitos): ")
    
    while not dni.isdigit() or len(dni) != 8:
        dni = input("DNI inválido. Ingrese nuevamente (8 dígitos): ")
    
    productos = []
    
    while True:
        producto = input("Ingrese el nombre del producto (o 'fin' para terminar): ")
        if producto.lower() == "fin":
            break
        
        try:
            cantidad = int(input("Ingrese la cantidad: "))
            precio = float(input("Ingrese el precio unitario: "))
        except ValueError:
            print("Error: ingrese valores numéricos válidos.\n")
            continue
        
        subtotal = cantidad * precio
        productos.append((producto, cantidad, precio, subtotal))
    
    print("\n=== Detalle de Boleta ===")
    total_sin_igv = sum([p[3] for p in productos])
    igv = total_sin_igv * 0.18
    total_final = total_sin_igv + igv
    
    print(f"Cliente: {cliente}")
    print(f"DNI: {dni}")
    print("-----------------------------")
    for prod in productos:
        print(f"{prod[0]} (x{prod[1]}) - S/ {prod[3]:.2f}")
    print("-----------------------------")
    print(f"Subtotal: S/ {total_sin_igv:.2f}")
    print(f"IGV (18%): S/ {igv:.2f}")
    print(f"Total a pagar: S/ {total_final:.2f}")
    print("=============================")

boleta_panperu()