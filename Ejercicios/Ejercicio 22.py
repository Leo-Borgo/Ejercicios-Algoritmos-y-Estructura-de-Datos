def ejercicio_22():
    objetos = []
    print("Ingrese los objetos de la mochila (escriba 'fin' para terminar)")
    while True:
        nombre = input("Nombre del objeto: ")
        if nombre.lower() == 'fin':
            break
        es_sable = input("¿Es un sable de luz? (s/n): ").lower() == 's'
        objetos.append({'nombre': nombre, 'es_sable': es_sable})
    
    # a. Sacar objetos hasta encontrar sable
    sables_encontrados = []
    objetos_sacados = []
    while objetos and not sables_encontrados:
        obj = objetos.pop()
        objetos_sacados.append(obj['nombre'])
        if obj['es_sable']:
            sables_encontrados.append(obj)
    
    print("\nObjetos sacados:", objetos_sacados)
    if sables_encontrados:
        print("¡Sable de luz encontrado!")
    else:
        print("No se encontró ningún sable de luz")
    
    # b. Contar sables totales
    num_sables = sum(1 for obj in objetos if obj['es_sable']) + len(sables_encontrados)
    print(f"Cantidad total de sables de luz: {num_sables}")

ejercicio_22()