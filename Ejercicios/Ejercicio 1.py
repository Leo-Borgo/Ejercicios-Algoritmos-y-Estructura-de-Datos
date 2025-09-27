def sucesion_fibonacci(n):
    num1, num2 = 0, 1
    print(num1)
    print(num2)
    
    for _ in range(n - 2):  # ya imprimimos los 2 primeros
        siguiente = num1 + num2
        print(siguiente)
        num1, num2 = num2, siguiente