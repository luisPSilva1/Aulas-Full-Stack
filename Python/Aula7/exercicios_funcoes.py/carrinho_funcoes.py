produtos = []
precos = []

def adicionar_produto():
    nome = input("Digite o produto a ser adicionado: ")
    preco = float(input("Digite o preço: "))

    produtos.append(nome)
    precos.append(preco)

    print("Produto adicionado com sucesso!")

def listar_produtos():
    print("\n=== CARRINHO ===")
    if len(produtos) == 0:
        print("Carrinho vazio")
        return
    
    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]} - R$ {precos[i]:.2f}")

def remover_produto():

    if len(produtos) == 0:
            print("Carrinho vazio, não há o que remover!")
            return
    listar_produtos()
    
    indice = int(input("Digite o índice do produto para remover: "))

    if indice >= 0 and indice < len(produtos):
        produtos.pop(indice)
        precos.pop(indice)

        print("Produto removido!")
    else:
        print("Índice inválido")

def calcular_total():
    total = sum(precos)
    return f"O preço total é: {total:.2f} R$"
    
while True:
    print("\n=== MENU ===")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Remover produto")
    print("4 - Mostrar total")
    print("5 - Sair")

    escolha = input("\nEscolha uma opção: ")
    
    if escolha not in ["1","2","3","4","5"]:
        print("Opção inválida, escolha outra")
        continue
        
    if escolha == "5":
        print("Encerrando programa.")
        break

    match escolha:
        case "1":
            adicionar_produto()
        
        case "2":
            listar_produtos()
        
        case "3":
            remover_produto()
        
        case "4":
            print(calcular_total())