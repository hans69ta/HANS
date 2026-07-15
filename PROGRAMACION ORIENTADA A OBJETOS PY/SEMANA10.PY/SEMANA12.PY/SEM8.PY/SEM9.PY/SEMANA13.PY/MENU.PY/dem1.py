nombre = ""
edad = ""

while True:
    print("\n==== DATOS DEL ESTUDIANTE ====")
    print("1. Registrar datos")
    print("2. Mostrar datos")
    print("3. Limpiar datos")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        edad = input("Edad: ")
        print("Datos registrados correctamente.")

    elif opcion == "2":
        if nombre == "" and edad == "":
            print("No hay datos registrados.")
        else:
            print("Nombre:", nombre)
            print("Edad:", edad)

    elif opcion == "3":
        nombre = ""
        edad = ""
        print("Datos eliminados correctamente.")

    elif opcion == "4":
        print("Gracias por usar el programa.")
        break

    else:
        print("Opción no válida. Intente nuevamente.")