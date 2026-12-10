Hamburguer = 0
XBacon = 0
batataFrita = 0
Refrigerante = 0
pedido = 0
subHamburguer = 0
subXBacon = 0
subbatata = 0
subRefrigerante = 0

while pedido != 5:

    print("1 - Hambúrguer - R$ 18,00")
    print("2 - X-Bacon - R$ 22,00")
    print("3 - Batata frita - R$ 12,00")
    print("4 - Refrigerante - R$ 7,00")
    print("5 - Finalizar pedido")

    pedido = int(input("\nQual opção você deseja? "))

    match pedido:
        
        case 1:
            Hamburguer = int(input("Digite a quantidade de hambúrgueres desejada: "))

            if Hamburguer >= 1:
                subHamburguer = Hamburguer * 18

            else:
                print("Quantidade não informada")

        case 2:
            XBacon = int(input("Digite a quantidade de X-Bacon desejada: "))

            if XBacon >= 1:
                subXBacon = XBacon * 22

            else:
             print("Quantidade não informada")

        case 3:
            batataFrita = int(input("Digite a quantidade de Batata frita desejada: "))

            if batataFrita >= 1:
                    subbatata = batataFrita * 12

            else:
                print("Quantidade não informada")

        case 4:
            Refrigerante = int(input("Digite a quantidade de Refrigerante desejada: "))

            if Refrigerante >= 1:
                subRefrigerante = Refrigerante * 7

            else:
                print("Quantidade não informada")

        case 5:
            valor = subHamburguer + subXBacon + subbatata + subRefrigerante
            print(f"O valor total é: R$ {valor:.2f}")

        case _:
            print("Código inválido")