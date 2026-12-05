import random

receitas = {
    "Macarronada":["macarrão", "molho de tomate", "queijo"],
    "Arroz de forno":["arroz", "bacon", "queijo"],
    "Sopa de legumes":["cenoura", "couve", "macarrão", "bacon"],
    "Tapioca":["leite condensado", "coco ralado"],
    "Omelete":["ovo", "lemom peper"],
}

#FUNCAO 01: SORTEAR OS PRATOS CONFORME O NUMERO DE DIAS
#Criando minha função
def sortear_cardapio(dias):
    #random.sample sorteia sem repetir
    return random.sample(list(receitas), dias)

def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("Cardapio da semana\n")

        for prato in cardapio:
            arquivo.write(f"Prato: {prato} \n")

try:
    dias_inseridos_pelo_usuario = int(input("Qauntos dias vamos planejar??"))

    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)

    salvar(cardapio)

except ValueError:
    print("xiiiiii deu errado ein")