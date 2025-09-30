def ejercicio_8():
    numero = int(input("Ingrese un número decimal: "))
    if numero == 0:
        binario = "0"
    else:
        binario = ""
        temp = numero
        while temp > 0:
            binario = str(temp % 2) + binario
            temp = temp // 2
    print(f"El número {numero} en binario es: {binario}")

ejercicio_8()