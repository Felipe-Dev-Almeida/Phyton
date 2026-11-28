# Programa para somar 15 números inteiros

soma = 0

for i in range(15):
    numero = int(input("Digite um número inteiro: "))
    soma = soma + numero

print("A somatória dos 15 números é:", soma)