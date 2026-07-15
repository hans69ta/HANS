import os
os.system("cls")

recuentos = dict()
nombres = ['csev', 'csev', 'zqian', 'cwen']

for nombre in nombres:
    recuentos[nombre] = recuentos.get(nombre, 0) + 1

print(recuentos)
