import math

def ejercicio_9():
    n = float(input("Ingrese el número n: "))
    b = float(input("Ingrese la base b: "))
    resultado = math.log(n) / math.log(b)
    print(f"log_{b}({n}) = {resultado}")

ejercicio_9()