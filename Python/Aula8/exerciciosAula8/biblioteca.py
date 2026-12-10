livros = []

def cadastrar():
    titulo = input("Título: ")
    autor = input("Autor: ")
    ano = input("Ano: ")

    novo_livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": True,
    }

    if titulo == "" or autor == "":
        print("Erro! Não pode cadastrar livro sem título ou autor.")
        return
    
    elif titulo in novo_livro:
        print("Livro já cadastrado")
    else:
        novo_livro[livro] = {
            "titulo": titulo,
            "autor": autor,
            "ano": ano,
        }  

def listar_livro():
    if len(novo_livro):

while True:
    print("\n===== BIBLIOTECA =====") 
    print("1 - Cadastrar livro") 
    print("2 - Listar livros") 
    print("3 - Consultar livro") 
    print("4 - Realizar empréstimo") 
    print("5 - Devolver livro") 
    print("6 - Sair")

    escolha = input("Escolha uma opção: ")

    match escolha:
        
        case "1":
            cadastrar()