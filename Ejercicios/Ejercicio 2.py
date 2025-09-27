# Implementar una función que calcule la suma de todos los números enteros comprendidos
# entre cero y un número entero positivo dado.

def f_gauss():
    num = int(input("Elegir  un numero natural: "))
    s = num * (num + 1) / 2
    print(s)

f_gauss()