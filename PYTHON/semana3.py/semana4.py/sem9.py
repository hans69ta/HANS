import os
os.system("cls")

def multi(Num):
    if Num > 0:
        res = list(range(Num, Num*10+1, Num))
        return res
    else:
        return []

n = int(input('ingrese un numero: '))
print(multi(n))
print(n)
