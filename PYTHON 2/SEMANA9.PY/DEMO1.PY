import os
os.system("cls")

mensaje = 'hola' + ' ' + 'mundo'
print(mensaje)

mensaje3 = 'hola'
mensaje3 += ' '
mensaje3 += 'mundo'
print(mensaje3)
print('-------------------------------')

lenguajes = ["python", 'java', 'c', 'c++']
lenguajes.remove("java")  
print(lenguajes)

print('-------------------------------')

lenguajes = ["python", 'java', 'c', 'c++']
lenguajes.insert(2, "hans")
print(lenguajes)
print('-------------------------------')

lenguajes = ["python", 'java', 'c', 'c++']
lenguajes.append("haskel")  
print(lenguajes)
