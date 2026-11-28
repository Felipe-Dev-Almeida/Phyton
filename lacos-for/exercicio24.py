# Programa para imprimir a tabuada de 1 a 10

for numero in range(1, 11):
    print("\nTabuada do", numero)

    for i in range(1, 11):
        print(numero, "x", i, "=", numero * i)