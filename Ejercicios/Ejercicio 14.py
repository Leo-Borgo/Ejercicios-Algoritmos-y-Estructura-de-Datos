def ejercicio_14():
    numero = int(input("Ingrese un número entero: "))
    suma = sum(int(digito) for digito in str(abs(numero)))
    print(f"La suma de los dígitos de {numero} es: {suma}")

ejercicio_14()