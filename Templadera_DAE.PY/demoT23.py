#venta de terrenos por metro cuadrado
precio_por_metro_cuadrado = 35
area_del_terreno =float(input("ingrese el area del terreno en m2.:")) 
valor_terreno = precio_por_metro_cuadrado * area_del_terreno
impuesto = 0.03 * valor_terreno  
costo_total = valor_terreno + impuesto
impuesto = (valor_terreno  * 0.03) / 100
print(f"el costo total a pagar por el terreno es: s/. {costo_total}")
print(F"el impuesto a pagar es: s/.: {impuesto}")

