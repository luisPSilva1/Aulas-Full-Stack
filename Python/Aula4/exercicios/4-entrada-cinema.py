idade = int(input("Digite sua idade: "))
acompanhado = (input("Está acompanhado? (Sim/Não): ")).lower

positivo = "sim"
negativo = "não"

if idade >= 12 and idade <= 15:

    if acompanhado == positivo:
        print("Entrada permitida com responsável!")

    elif acompanhado == negativo:
        print("Entrada não permitida!")

    else:
        print("Resultado inválido!")

elif idade < 12:
    print("Entrada proibida mesmo com responsável!")

else:
    print("Pode entrar sem problemas")