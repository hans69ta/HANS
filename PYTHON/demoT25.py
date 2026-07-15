#listado de vendedores(CUADRO)
comision_porcentaje = 0.7
tipo_de_cambio = 3.24

vendedores = [
    {"vendedor": "Carmen", "ventas": 2500.00},
    {"vendedor": "Maria", "ventas": 3500.00},
    {"vendedor": "Luisa", "ventas": 2000.00}
]

for v in vendedores:
    v["comision"] = v["ventas"] * comision_porcentaje
    v["total_soles"] = v["ventas"] + v["comision"]
    v["total_dolares"] = v["total_soles"] / tipo_de_cambio

totales = {
    "ventas": sum(v["ventas"] for v in vendedores),
    "comision": sum(v["comision"] for v in vendedores),
    "soles": sum(v["total_soles"] for v in vendedores),
    "dolares": sum(v["total_dolares"] for v in vendedores)
}

print("Listado de vendedores:")
print(f"Comisión: {comision_porcentaje*100:.0f}%")
print(f"Tipo de cambio: {tipo_de_cambio}\n")

print(f"{'Vendedor':<10} {'Ventas':<10} {'Comisión':<10} {'Total S/.':<12} {'Total $':<10}")
for v in vendedores:
    print(f"{v['vendedor']:<10}{v['ventas']:<10.2f}{v['comision']:<10.2f}{v['total_soles']:<12.2f}{v['total_dolares']:<10.2f}")

print(f"\n{'TOTAL':<10}{totales['ventas']:<10.2f}{totales['comision']:<10.2f}{totales['soles']:<12.2f}{totales['dolares']:<10.2f}")
