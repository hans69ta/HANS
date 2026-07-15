
donacion = float(input("ingrese la cantidad de donacion:"))
produccion = 0.25 * donacion
soporte = 0.20 * donacion
marketing = 0.15 * (produccion + soporte)
contabilidad = 0.40 * (marketing + soporte)

recursos = donacion -(produccion + soporte + marketing )

print("produccion es:", produccion)
print("soporte es:", soporte)
print("marketing es:", marketing)
print("contabilidad es:", contabilidad)

   
