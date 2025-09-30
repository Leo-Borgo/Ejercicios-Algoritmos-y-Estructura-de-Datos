def ejercicio_26():
    def es_seguro(tablero, fila, col):
        for i in range(fila):
            if tablero[i] == col or \
               tablero[i] - i == col - fila or \
               tablero[i] + i == col + fila:
                return False
        return True
    
    def resolver(tablero, fila):
        if fila == 8:
            return True
        for col in range(8):
            if es_seguro(tablero, fila, col):
                tablero[fila] = col
                if resolver(tablero, fila + 1):
                    return True
                tablero[fila] = -1
        return False
    
    tablero = [-1] * 8
    if resolver(tablero, 0):
        print("Solución del problema de las 8 reinas:")
        print("(cada número indica la columna donde va la reina en esa fila)")
        print(tablero)
        print("\nRepresentación visual:")
        for i in range(8):
            for j in range(8):
                if tablero[i] == j:
                    print("♛", end=" ")
                else:
                    print("·", end=" ")
            print()
    else:
        print("No se encontró solución")

ejercicio_26()