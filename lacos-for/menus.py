
# Limpa o terminal com Python
import os
os.system("cls" if os.name == "nt" else "clear")

print("")
print("")
print("|********************************************|")
print("|********************************************|")
print("|          Programa Reajuste                |")
print("|               Python                       |")
print("|********************************************|")
print("|********************************************|")
print("")
print("")

# Criar um menu de opções
# 1) Soma total
# 2) Tabuada

print("Escolha uma opção: ")
print("\t 1) Soma Total")
print("\t 2) Tabuada")

opcao = int(input("Opção: "))

if opcao == 1:
    print("Você escolheu a opção 1")

    total = 0

    for x in range(1, 3):
        n = int(input("Digite um número: "))
        total = total + n

    print(f"Soma total: {total}")

elif opcao == 2:
    print("Você escolheu a opção 2")

    for numero in range(1, 11):
        print("\nTabuada do", numero)

        for i in range(1, 11):
            print(numero, "x", i, "=", numero * i)

else:
    print("Opção inválida!")
