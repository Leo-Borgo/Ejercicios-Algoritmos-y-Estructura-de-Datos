def ejercicio_7():
    n = int(input("Ingrese el valor de n: "))
    resultado = sum(1/i for i in range(1, n+1))
    print(f"h({n}) = {resultado}")

ejercicio_7()