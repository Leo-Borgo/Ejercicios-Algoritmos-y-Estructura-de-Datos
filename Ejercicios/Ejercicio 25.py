def ejercicio_25():
    n = int(input("Ingrese el número de filas: "))
    def calcular_fila(fila_anterior):
        if not fila_anterior:
            return [1]
        nueva_fila = [1]
        for i in range(len(fila_anterior)-1):
            nueva_fila.append(fila_anterior[i] + fila_anterior[i+1])
        nueva_fila.append(1)
        return nueva_fila
    print("Triángulo de Pascal:")
    fila = []
    for i in range(n):
        fila = calcular_fila(fila)
        print(fila)

ejercicio_25()