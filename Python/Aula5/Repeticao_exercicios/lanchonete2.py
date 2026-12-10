total = 0
opcao = 0

while opcao != 5:
    print("1 - Hambúrguer - R$ 18,00")
    print("2 - X-Bacon - R$ 22,00")
    print("3 - Batata frita - R$ 12,00")
    print("4 - Refrigerante - R$ 7,00")
    print("5 - Finalizar pedido")

    opcao = int(input("Escolha seu pedido: "))

    if opcao == 1:
        preco = 18
        produto = "hambúguer"

    elif opcao == 2:
        preco = 22
        produto = "X-Bacon"

    elif opcao == 3:
        preco = 12
        produto = "Batata frita"

    elif opcao == 4:
        preco = 7
        produto = "Refrigerante"

    elif opcao == 5:
        print = ("Finalizando pedido...")

    else:
        print("Quantidade inválida!")

    if opcao >= 1 and opcao <= 4:

        quantidade = int(input("Quantidade: "))

        if quantidade <= 0:
            print("Quantidade inválida!")

        else:
            subtotal = preco * quantidade
            total += subtotal

            print(f"{produto}: R$ {subtotal:.2f}")
            print(f"Total parcial: R$ {total:.2f}")

print("\n=====RESUMO=====")
print(f"Valor total: R$ {total:.2f}")
print("Obrigado pela preferência!")