def ejercicio_15():
    n = int(input("Ingrese un número: "))
    def buscar_raiz(inicio, fin, n):
        if inicio > fin:
            return fin
        medio = (inicio + fin) // 2
        if medio * medio == n:
            return medio
        elif medio * medio < n:
            return buscar_raiz(medio + 1, fin, n)
        else:
            return buscar_raiz(inicio, medio - 1, n)
    raiz = buscar_raiz(0, n, n)
    print(f"La raíz cuadrada entera de {n} es: {raiz}")

ejercicio_15()