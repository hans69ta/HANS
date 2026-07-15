#altura del inti rayme rocket

import math
def calcular_altura_maxima(V0):
    g = 9.81  # aceleración de la gravedad (m/s²)
    H = math.pow(V0, 2) / (2 * g)
    return H

# Programa principal
print("--- Ingeniería de Atracciones: Inti Raymi Rocket ---")
V0 = float(input("Ingrese la velocidad inicial V0 (m/s): "))

altura = calcular_altura_maxima(V0)
print(f"La altura máxima (H) alcanzada es: {altura:.3f} metros.")
