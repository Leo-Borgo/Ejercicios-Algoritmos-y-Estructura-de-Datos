def ejercicio_19():
    n = int(input("Ingrese el valor de n: "))
    def sucesion_f(n):
        if n == 1:
            return 2
        else:
            return n + 1 / sucesion_f(n-1)
    resultado = sucesion_f(n)
    print(f"f({n}) = {resultado}")

ejercicio_19()