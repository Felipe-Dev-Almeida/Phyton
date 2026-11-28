print("")
print("")
print("|********************************************|")
print("|********************************************|")
print("|          Programa Viagem                   |")
print("|               Python                       |")
print("|********************************************|")
print("|********************************************|")
print("")
print("")

# Dirigir o próprio carro
# Ir de Uber
# Ir de carona
# Ir de moto
# Ir andando

print("Menu")
print("\t1) Carro Próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Moto")
print("\t5) Andando")

opcao = int(input("Opção: "))

if opcao == 1:
    print("Você decidiu ir com o seu carro")

elif opcao == 2:
    print("Você decidiu ir de Uber")

elif opcao == 3:
    print("Você decidiu ir de carona")

elif opcao == 4:
    print("Você decidiu ir de moto")

elif opcao == 5:
    print("Você decidiu ir andando")

else:
    print("Opção inválida!")