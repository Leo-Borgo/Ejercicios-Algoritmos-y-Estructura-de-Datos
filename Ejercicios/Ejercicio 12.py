def ejercicio_12():
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))
    a_temp, b_temp = a, b
    while b_temp != 0:
        a_temp, b_temp = b_temp, a_temp % b_temp
    print(f"El MCD de {a} y {b} es: {a_temp}")

ejercicio_12()