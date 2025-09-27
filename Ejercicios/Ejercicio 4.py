# Implementar una función para calcular la potencia dado dos números enteros, el primero re-
# presenta la base y segundo el exponente.

def potencia():
    n1 = int(input("Elegir numero natural N1: "))
    n2 = int(input("Elegir numero natual N2: "))
    for _ in range(n2):
        potencia = n1 * n1 
    print("N1:",n1,"N2:",n2,"Potencia:",potencia)

potencia()