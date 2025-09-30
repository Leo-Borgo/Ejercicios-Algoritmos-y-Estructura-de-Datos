def ejercicio_24():
    n = int(input("Ingrese el número de discos: "))
    def torres_hanoi(n, origen='A', destino='C', auxiliar='B'):
        if n == 1:
            print(f"Mover disco 1 de {origen} a {destino}")
            return 1
        else:
            movimientos = torres_hanoi(n-1, origen, auxiliar, destino)
            print(f"Mover disco {n} de {origen} a {destino}")
            movimientos += 1
            movimientos += torres_hanoi(n-1, auxiliar, destino, origen)
            return movimientos
    total = torres_hanoi(n)
    print(f"Total de movimientos: {total}")

ejercicio_24()