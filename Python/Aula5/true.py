while True:

    x = int(input("Digite o valor de X: "))
    y = int(input("Digite o valor de Y: "))

    if x == y:
        print("Valores iguais. Programa encerrado!")
        break

    elif x < y:
        print("Ordem crescente")

    else:
        print("Ordem decrescente")