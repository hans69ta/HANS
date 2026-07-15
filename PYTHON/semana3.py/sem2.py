def test():
    global o
    o = 5 
    print(o)
o = 10
test()
print(o)
#
def test():
    return "cadena retornada"
cadena = test()
print(cadena)
#
def test():
    return [1,2,3,4,5]
print(test())
print(test()[-1])
print(test()[1:4])
#
def test():
    return "una cadena",20,[1,2,3]
cadena,numero,lista=test()
print(cadena)
print(numero)
print(lista)


