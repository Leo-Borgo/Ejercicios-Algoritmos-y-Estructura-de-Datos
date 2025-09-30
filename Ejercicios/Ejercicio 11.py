def ejercicio_11():
    numero = int(input("Ingrese un número entero: "))
    invertido = 0
    negativo = numero < 0
    temp = abs(numero)
    while temp > 0:
        invertido = invertido * 10 + temp % 10
        temp = temp // 10
    if negativo:
        invertido = -invertido
    print(f"Número invertido: {invertido}")

ejercicio_11()