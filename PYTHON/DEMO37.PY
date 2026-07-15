#ejercicio n1
print("\n---EJERCICIO DE CALCULO---")
precio=float(input("Ingrese el monto de su compra: "))
desc=precio*0.20
total=precio-desc
print("\n--- RECIBO DE COMPRA ---")
print(f"total de compra : S/.{precio:.2f}")
print(f"Descuento (20%): S/.{desc:.2f}")       
print(f"Total a pagar : S/.{total:.2f}")
