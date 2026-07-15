import os
os.system("cls")

def contraseña():
    clave_correcta = "chupacabras"
    intento = ""

    while intento != clave_correcta:
        intento = input("Introduce una palabra secreta: ")
        if intento != clave_correcta:
            print("Contraseña incorrecta. Intenta de nuevo.\n")
    
    print("¡Acceso concedido! Has ingresado la contraseña correcta.")

contraseña()
