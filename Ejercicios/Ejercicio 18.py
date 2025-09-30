def ejercicio_18():
    filas = int(input("Ingrese número de filas: "))
    columnas = int(input("Ingrese número de columnas: "))
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            elemento = int(input(f"Elemento [{i}][{j}]: "))
            fila.append(elemento)
        matriz.append(fila)
    def mostrar_matriz(matriz, i=0, j=0):
        if i >= len(matriz):
            return
        if j >= len(matriz[i]):
            print()
            mostrar_matriz(matriz, i+1, 0)
        else:
            print(matriz[i][j], end=" ")
            mostrar_matriz(matriz, i, j+1)
    print("Matriz:")
    mostrar_matriz(matriz)

ejercicio_18()