def ejercicio_13():
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))
    a_temp, b_temp = a, b
    while b_temp != 0:
        a_temp, b_temp = b_temp, a_temp % b_temp
    mcd = a_temp
    mcm = abs(a * b) // mcd
    print(f"El MCM de {a} y {b} es: {mcm}")

ejercicio_13()