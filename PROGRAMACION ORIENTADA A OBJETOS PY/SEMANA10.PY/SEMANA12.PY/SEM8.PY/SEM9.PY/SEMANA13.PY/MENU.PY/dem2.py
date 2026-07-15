class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

producto = None

while True:
    print("\n=== SISTEMA DE PRODUCTOS ===")
    print("1. Registrar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        producto = Producto(nombre, precio)
        print("Producto registrado.")

    elif opcion == "2":
        if producto:
            print("\nDATOS DEL PRODUCTO")
            print("Nombre:", producto.nombre)
            print("Precio:", producto.precio)
        else:
            print("No hay producto registrado.")

    elif opcion == "3":
        if producto:
            buscar = input("Ingrese el nombre del producto: ")
            if buscar.lower() == producto.nombre.lower():
                print("Producto encontrado.")
                print("Nombre:", producto.nombre)
                print("Precio:", producto.precio)
            else:
                print("Producto no encontrado.")
        else:
            print("No hay producto registrado.")

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")