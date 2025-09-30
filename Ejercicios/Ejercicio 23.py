def ejercicio_23():
    x = int(input("Ingrese coordenada x inicial (0-15): "))
    y = int(input("Ingrese coordenada y inicial (0-15): "))
    movimientos = [(x, y)]
    print(f"Posición inicial: ({x}, {y})")
    while not (x in [0, 15] or y in [0, 15]):
        if x < 7.5:
            x -= 1
        elif x > 7.5:
            x += 1
        elif y < 7.5:
            y -= 1
        else:
            y += 1
        movimientos.append((x, y))
    print("Camino de salida:")
    for mov in movimientos:
        print(mov)

ejercicio_23()