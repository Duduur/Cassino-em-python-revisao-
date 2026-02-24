import random

# deposito = int(input("Deposite um valor acima de 5 reias para começar: R$"))

# apostar = str(input("Começar a postar? (s/n) : "))

simbolos = ["🐸", "🍒",  "💸", "🧧", "🕸️"]

def aleatoriedade(simbolos):
    #Essa linha tá aleatoriezando os itens dentro da lista atravez da biblioteca random.
    resultado = random.choices(simbolos, k=3)
        #O choices e a função que pega mais de um item da lsita e exibe
        # E o K é quantos itens eu quero que o choices pega da lista
    return resultado

def validando_resultados(colunas):

    if colunas[0] == colunas[1] and colunas[1] == colunas[2]:
        return "PARABES!!, Sorte  Maximaa 🎉🥳🎉 "

        # Set =  ele cria um conjunto que nao permite valores repetidos
        # Len = Conta quantos elementos tem 
    elif len(set(colunas)) == 2:
        #Essa linha ta perguntando quantos valores diferentes tem na lsita
        return "Foi quase 😮"
    else:
        return "Não foi dessa vez 😣"

def tabela_cassino(colunas):

    print("=" * 25)
    print("|    🎰CASSINO PERERECA     |")
    print("=" *25)
    print(f"| {colunas[0]} | {colunas[1]} | {colunas[2]} |")
    print("=" * 25)

colunas = aleatoriedade(simbolos)
tabela_cassino(colunas)
print(validando_resultados(colunas))