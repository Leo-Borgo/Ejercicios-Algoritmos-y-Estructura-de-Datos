def ejercicio_20():
    cantidad = int(input("¿Cuántos elementos tiene la lista?: "))
    lista = []
    for i in range(cantidad):
        elemento = int(input(f"Elemento {i+1}: "))
        lista.append(elemento)
    valor = int(input("Ingrese el valor a buscar: "))
    def busqueda_secuencial(lista, valor, i=0):
        if i >= len(lista):
            return False
        if lista[i] == valor:
            return True
        return busqueda_secuencial(lista, valor, i+1)
    encontrado = busqueda_secuencial(lista, valor)
    if encontrado:
        print(f"El valor {valor} SÍ está en la lista")
    else:
        print(f"El valor {valor} NO está en la lista")

ejercicio_20()