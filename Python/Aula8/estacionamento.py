estacionamento = {}

opcao = 0

while opcao != 4:
    print("\n1. Registrar entrada de veículo.")
    print("2. Registrar saída de veículo.")
    print("3. Consultar quantidade de veículos registrados.")
    print("4. Encerrar o sistema.")

    opcao = int(input("Escolha: "))

    # REGISTRAR ENTRADA
    if opcao == 1:

        placa = input("Digite a placa: ").upper()

        if placa in estacionamento:
            print("Este veículo já está estacionado!")

        else:
            modelo = input("Digite o modelo do veículo: ")

            estacionamento[placa] = {
                "modelo": modelo
            }

            print("Entrada registrada com sucesso!")

    # REGISTRAR SAÍDA
    elif opcao == 2:
        placa = input("Digite a placa: ").upper()

        if placa not in estacionamento:
            print("Veículo não encontrado!")

        else:
            horas = int(input("Quantas horas permanceu? "))

            if horas <= 0:
                print("Tempo inválido")
            else:
                if horas == 1:
                    valor = 10
                else:
                    valor = 10 + (horas - 1) * 5

            print("\n===== COMPROVANTE =====")
            print(f"Placa: {placa}")
            print(f"Modelo: {estacionamento[placa]['modelo']}")
            print(f"Horas: {horas}")
            print(f"Valor a pagar: R$ {valor:.2f}")

            del estacionamento[placa]

            print("Saída registrada.")

    # CONSULTAR VEÍCULOS
    elif opcao == 3:

        if len(estacionamento) == 0:
            print("Estacionamento vazio!")

        else:
            print("\n===== VEÍCULOS ESTACIONADOS =====")

            for placa, dados in estacionamento.items():

                print(f"\nPlaca: {placa}")
                print(f"Modelo: {dados['modelo']}")

            print(f"\nTotal de veículos: {len(estacionamento)}")

    elif opcao == 4:
        print("Sistema encerrado!")

    else:
        print("Opção inválida!")