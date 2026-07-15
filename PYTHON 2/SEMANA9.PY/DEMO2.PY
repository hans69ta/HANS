#TUPLASl DICCIONARIOS
lenguajes=("python","java","c","c++")
lenguajes[0]
lenguajes[-2]
print(lenguajes[0])
print(lenguajes[-2])
#editar
print ('-------------------------------')
d={"python":1991, "c":1972, "java":1996}
print(d["java"])
#insertar
print('-------------------------------')
d={"python":1991, "c":1972, "java":1996}
d["elixir"]=2011
print(d)
#eliminar
print('-------------------------------')
d={"python":1991, "c":1972, "java":1996}
d["elixir"]=2011
d["python"]=3000
del d["c"]
print(d)
