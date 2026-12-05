agenda = {
    "Felipe": "11999999999",
    "João": "11988888888",
    "Maria": "11977777777"
}

nome = input("Digite o nome do contato: ")

telefone = agenda.get(nome)

if telefone:
    print("Telefone:", telefone)
else:
    print("Contato não encontrado")