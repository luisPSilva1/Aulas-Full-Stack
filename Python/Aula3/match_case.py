saldo = 1000

print("===== CAIXA ELETRÔNICO =====")
print("1 - Consultar Saldo")
print("2 - Realizar Depósito")
print("3 - Realizar Saque")
print("4 - Sair")

opcao = int(input("Escolha uma opção: "))

match opcao:
    case 1:
        print(f"Saldo disponível: {saldo}")
    case 2:
        deposito = float(input("Digite o valor do depósito que você deseja realizar: "))
        if deposito > 0:
            saldo = saldo + deposito
            print("Depósito realizado!")
            print(f"Saldo atualizado: {saldo}")
        else:
            print("Valor inválido")
    case 3:
        saque = float(input("Digite o valor do saque desejado: "))
        if saque <= saldo:
            saldo = saldo - saque

            print("Saque realizado!")
            print(f"Novo saldo: {saldo}")
        else:
            print("Valor não disponível no saldo")
    case 4:
        print("Obrigado por utilizar o caixa eletrônico")
    case _:
        print("Opção inválida")