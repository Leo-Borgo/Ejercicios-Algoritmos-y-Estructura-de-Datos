def ejercicio_16():
    n = int(input("Ingrese el valor de n: "))
    a = float(input("Ingrese el primer valor (a): "))
    r = float(input("Ingrese la razón (r): "))
    def sucesion_geometrica(n, a, r):
        if n == 0:
            return a
        return r * sucesion_geometrica(n-1, a, r)
    resultado = sucesion_geometrica(n, a, r)
    print(f"El valor en la posición {n} es: {resultado}")

ejercicio_16()