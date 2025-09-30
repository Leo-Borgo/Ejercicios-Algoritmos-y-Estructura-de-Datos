def ejercicio_21():
    cantidad = int(input("¿Cuántos elementos tiene la lista ordenada?: "))
    lista = []
    for i in range(cantidad):
        elemento = int(input(f"Elemento {i+1}: "))
        lista.append(elemento)
    valor = int(input("Ingrese el valor a buscar: "))
    def busqueda_binaria(lista, valor, inicio=0, fin=None):
        if fin is None:
            fin = len(lista) - 1
        if inicio > fin:
            return False
        medio = (inicio + fin) // 2
        if lista[medio] == valor:
            return True
        elif lista[medio] < valor:
            return busqueda_binaria(lista, valor, medio+1, fin)
        else:
            return busqueda_binaria(lista, valor, inicio, medio-1)
    encontrado = busqueda_binaria(lista, valor)
    if encontrado:
        print(f"El valor {valor} SÍ está en la lista")
    else:
        print(f"El valor {valor} NO está en la lista")

ejercicio_21()