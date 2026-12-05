#-------------------------TUPLAS-----------------------
lista = [643, 84.0, "nfshbfs"]

tuplas = ()
data_nascimento = (5, 5, 2010)
print(data_nascimento[2])

#desempacotar a tupla 
dia, mes, ano = data_nascimento

print(f"O pietro nasceu em: {dia}/{mes}/{ano}")

#------------------------DICIONARIO-------------------
nomes = ["Brenda", "Thiago", "Kelvyn"]

aluna = {"nome": "Brenda", "idade":25, "nota":10}
aluno = {"nome": "Thiago", "idade":20, "nota":9.9}
print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->" , valor)

alunos = [
    {"nome": "Brenda", "idade":25, "nota":10},
    {"nome": "Kelvyn", "idade":18, "nota":9.9},
    {"nome": "Thiago", "idade":25, "nota":11}   
]

for i in alunos:
    print(i["nome"], "tirou a nota", i["nota"])