#3
compra = float(input("Ingrese el monto de su compra: "))

if compra >= 200:
    descuento = compra * 0.10
    total = compra - descuento
else:
    total = compra

print("El total a pagar es:", total)
