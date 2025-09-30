def ejercicio_27():
    valor_final = float(input("Ingrese el valor final: "))
    primer_valor = float(input("Ingrese el primer valor: "))
    razon = float(input("Ingrese la razón: "))
    resultado = []
    valor = primer_valor
    while valor <= valor_final:
        resultado.append(valor)
        valor *= razon
    print("Sucesión geométrica:", resultado)

ejercicio_27()