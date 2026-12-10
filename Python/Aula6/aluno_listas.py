alunos = []

while True:

    print("\n===== SISTEMA DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Pesquisar aluno")
    print("4 - Remover aluno")
    print("5 - Quantidade de alunos")
    print("6 - Organizar aluno")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do aluno: ")
        if nome in alunos:
            print("Aluno já cadastrado.")
        else:
            alunos.append(nome)
            print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        print("\n===== ALUNOS CADASTRADOS =====")

        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")

        else:
            for aluno in alunos:
                print(aluno)

    elif opcao == "3":
        procura = input("Digite o nome do aluno a ser procurado: ")
        if procura in alunos:
            print(f"O aluno foi encontrado: {procura}")
        else:
            print("Aluno não encontrado")

    elif opcao == "4":
        retira = input("Digite o nome do aluno a ser retirado: ")
        if retira in alunos:
            alunos.remove(retira)
            print(f"O aluno {retira} foi removido da lista")

        else:
            print("Aluno não encontrado!")

    elif opcao == "5":
        if len(alunos) != 0:
            print(f"A quantidade de alunos é: {alunos}")
        else:
            print("Lista vazia")

    elif opcao == "6":
        if len(alunos) != 0:
            alunos.sort()
            print(f"A lista de alunos ordenada é: {alunos}")
        else:
            print("Lista vazia")

    elif opcao == "7":
        print("Encerrando programa!")
        break

    else:
        print("Opção inválida, escolha outra!")