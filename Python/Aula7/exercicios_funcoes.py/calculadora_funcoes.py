def somar (num1, num2):
    return num1 + num2

def subtrair (num1, num2):
    return num1 - num2

def multiplicar (num1, num2):
    return num1 * num2

def dividir (num1, num2):
    return num1 / num2

while True:
    print("\n1-Soma")
    print("2-Subtração")
    print("3-Multiplicação")
    print("4-Divisão")
    print("5-Sair")

    escolha = input("Escolha qual cálculo você deseja realizar: ")

    #condição de saída
    if escolha == "5":
        print("Encerrando calculadora...")
        break

    num1 = float(input("Digite um número: "))
    num2 = float(input("Digite mais um número: "))

    match escolha:
        case "1":
            print(somar(num1, num2))

        case "2":
            print(subtrair(num1, num2))

        case "3":
            print(multiplicar(num1, num2))

        case "4":
            if num2 != 0:
                print(dividir(num1, num2))
            else:
                print("A divisão não pode ser realizada por 0!")

        case _:
            print("Opção inválida, escolha outra!")