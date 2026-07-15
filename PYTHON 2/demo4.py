#monitor de transacciones
import os
os.system("cls")
def monitor_transacciones():
    print("--- Monitor de Transacciones: LarcoMar Vivo (5 ventas) ---")
    
    total_bruto = 0.0  # acumulador del monto total
    
    for i in range(1, 6):  # exactamente 5 transacciones
        try:
            monto = float(input(f"Ingrese el monto de la Transacción N° {i} (S/): "))
        except ValueError:
            print("Error: ingrese un valor numérico válido.\n")
            continue
        
        total_bruto += monto
        print(f"(Acumulado temporal S/: {total_bruto:.2f})\n")
    
    print("=== RESUMEN FINAL DEL DÍA (LarcoMar Vivo) ===")
    print(f"Total Bruto Acumulado de 5 Transacciones: S/ {total_bruto:.2f}")
monitor_transacciones()