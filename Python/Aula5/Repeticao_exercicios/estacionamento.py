contador_entrada = 0
escolha = 0

while escolha != 4:
    print("\n1. Registrar entrada de veículo.")
    print("2. Registrar saída de veículo.")
    print("3. Consultar quantidade de veículos registrados.")
    print("4. Encerrar o sistema.")

    escolha = int(input("\nQual opção você deseja? "))

    match escolha:
        
        case 1:
            contador_entrada += 1
            print("entrada registrada")

        case 2:
            hora = 0
            if contador_entrada <= 0:
                print("Não existem veículos registrados!")

            elif contador_entrada > 0:
                hora = int(input("Quantas horas permaneceu? "))

                if hora == 1:
                    print(f"O valor a ser pago é: R$ 10")
                    contador_entrada -= 1

                elif hora > 1:
                    hora_contada = 10 + (hora - 1) * 5
                    print(f"Horas a ser pagas: R$ {hora_contada}")
                    contador_entrada -= 1

                else:
                    print("Tempo inválido!")

        case 3:
            print(f"Veículos registrados: {contador_entrada}")

        case 4:
            print("Até mais!")
            break