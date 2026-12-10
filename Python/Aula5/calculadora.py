escolha = ''
while escolha != "5":
    print("\n1-Soma")
    print("2-Subtração")
    print("3-Multiplicação")
    print("4-Divisão")
    print("5-Sair")

    escolha = input("Qual opção você deseja? ")
    
    match escolha:
        
        case "1":
            num1 = float(input("Digite um número: "))
            num2 = float(input("Digite mais um número: "))
            soma = num1 + num2
            print("-" * 20)
            print(f"{soma}")
            print("-" * 20)
        
        case "2":
            num1 = float(input("Digite um número: "))
            num2 = float(input("Digite mais um número: "))
            subtrair = num1 - num2
            print("-" * 20)
            print(f"{subtrair}")
            print("-" * 20)
            
        case "3":
            num1 = float(input("Digite um número: "))
            num2 = float(input("Digite mais um número: "))
            multiplicar = num1 * num2
            print("-" * 20)
            print(f"{multiplicar}")
            print("-" * 20)
                    
        case "4":
                num1 = float(input("Digite um número: "))
                num2 = float(input("Digite mais um número: "))
                if num2 == 0:
                    print("Cálculo inválido!")
                else:   
                    dividir = num1 / num2
                    print("-" * 20)
                    print(f"{dividir}")
                    print("-" * 20)
            
        case "5":
            print("Até mais!")
            break
        
        case _:
            print("Opção inválida.")