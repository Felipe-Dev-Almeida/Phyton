# Programa para exibir a tabuada de um número

numero = int(input("Digite um número para ver sua tabuada: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)