def ejercicio_17():
    cantidad = int(input("¿Cuántos elementos tiene el vector?: "))
    vector = []
    for i in range(cantidad):
        elemento = int(input(f"Elemento {i+1}: "))
        vector.append(elemento)
    def mostrar_vector(vector, i=0):
        if i < len(vector):
            print(vector[i], end=" ")
            mostrar_vector(vector, i+1)
    print("Vector: ", end="")
    mostrar_vector(vector)
    print()

ejercicio_17()