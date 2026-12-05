nome = "Felipe"
nome = "Gabriel"

nomes = ["Felipe", "Gabriel", "Lucas", "Felipe.S", "Joao", "Crevelaro"]

aleatorios = [1.45, 34, "teste"]

#------------------------ MANIPULAÇÃO DE LISTAS ------------------------#

#Cria uma lista
frutas = ["maça", "banana", "abóbora", "tomate", "morango"]

print(frutas)
print(*frutas)
print(*frutas, sep = ",")
print(f"A fruta do indice 2 é: {frutas[2]}")

#Adicionar um item MO FIM DA LISTA
frutas.append("Pera")

frutas.insert(3, "Carambola")

#excluir 1 item da lista
frutas.remove("banana")
frutas.pop(0)
#sort -> ele prioriza as letras maiusculas
frutas.sort(key=str.lower)
#Irá deixar na ordem alfabética
print(frutas)
itens_compra = ["arvore de natal",
                "bolinhas",
                "pisca pisca"]
print(itens_compra)

for item in itens_compra :
    print(item)