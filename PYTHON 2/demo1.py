#validacion de acceso
import os
os.system("cls")

def validar_acceso():
    clave_correcta = "clave"
    intentos = 0
    max_intentos = 3

    print("--- Sistema de Reservas: Oxapampa CITY TOURS ---")

    while intentos < max_intentos:
        entrada = input(f"Intento {intentos + 1}. Ingrese la contraseña: ")
        if entrada == clave_correcta:
            print("Acceso concedido. ¡Bienvenido al sistema!")
            break
        else:
            intentos += 1
            if intentos < max_intentos:
                print(f"Contraseña incorrecta. Le quedan {max_intentos - intentos} intentos.\n")
            else:
                print("Ha agotado sus 3 intentos. Acceso denegado permanentemente.")
print(validar_acceso())

    
