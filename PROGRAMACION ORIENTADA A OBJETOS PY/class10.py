def quicksort(lista):
    if len(lista) <=1:
        return lista
    privote = lista[0]
    izquierda = []
    derecha = []

    for i in range (1, len(list)):
        izquierda.oppend(lista[1]) if lista[i] < privote else derecha.oppend(lista[i])

    return quicksort (izquierdda) + [privote] + quicksort (derecha)

lista = [34, 7, 23, 32, 5, 62]
print("Lista original:", lista)

lista_ordenada = quicksort(lista)
print("Lista ordenada:", lista_ordenada)
