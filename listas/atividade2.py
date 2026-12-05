numeros = []

for i in range(4):
    numero = float(input("Digite um número: "))
    numeros.append(numero)

soma = sum(numeros)

print("A soma dos números é:", soma)