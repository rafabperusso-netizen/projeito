#informações da locadora
filmes = [ "Guardiões da galáxia" , "A cinco passos de você" , "Harry Potter" , "Creed" , "As branquelas"] 
#
filmesAlugados = []

client = []

def alugarFilme(nome, filme):
    nome = input("Digite seu nome: ")
    nome = nome.capitalize()
    client.append(nome)
    print("Filmes disponíveis para aluguel: ")
    for i in filmes:
        print(i)
        
    filme = input("Digite o nome do filme que deseja alugar: ")
    filme = filme.title()
    if filme in filmes:
        print("Filme alugado com sucesso!")
        filmes.remove(filme)
        filmesAlugados.append(filme)
    else:
        print("Filme não disponível para aluguel.")
    
def devolverFilme(nome, filme):
    nome = input("Digite seu nome: ")
    nome = nome.capitalize()
    
    if nome in client:
        filme = input("Digite o nome do filme que deseja devolver: ")
        filme = filme.title()
        
        if filme in filmesAlugados:
            print("Filme devolvido com sucesso!")
            filmesAlugados.remove(filme)
            filmes.append(filme)
        else:
            print("Você não alugou esse filme.")
            
    else:
        print("Nome não encontrado. Por favor, alugue um filme primeiro.")

while True:
    print("Bem-vindo à locadora! O que você deseja fazer?")
    print("1 - Alugar um filme")
    print("2 - Devolver um filme")
    print("3 - Sair")
    
    escolha = input("Digite o número da opção desejada: ")
    
    if escolha == "1":
        alugarFilme(client, filmes)
    elif escolha == "2":
        devolverFilme(client, filmesAlugados)
    elif escolha == "3":
        print("Obrigado por usar a locadora! Até a próxima!")
        break
    else:
        print("Opção inválida. Por favor, tente novamente.")