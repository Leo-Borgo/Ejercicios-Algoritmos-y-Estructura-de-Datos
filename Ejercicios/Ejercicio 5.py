# Desarrollar una función que permita convertir un número romano en un número decimal.

def n_romano():
    valores_romanos = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    
    num = input("Elija un número romano: ").upper()  # convertir a mayúsculas por si acaso
    resultado = 0

    for i in range(len(num)):
        valor_actual = valores_romanos[num[i]]
        
        # mirar la siguiente letra si existe
        if i + 1 < len(num):
            valor_siguiente = valores_romanos[num[i + 1]]
            if valor_actual < valor_siguiente:
                resultado -= valor_actual  # restamos si es menor que la siguiente
            else:
                resultado += valor_actual  # sumamos si es mayor o igual
        else:
            resultado += valor_actual  # última letra, siempre sumamos

    print(f"El número decimal es: {resultado}")

n_romano()