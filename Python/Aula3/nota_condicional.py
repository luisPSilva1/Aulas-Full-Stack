nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

final = (nota1 + nota2 + nota3) / 3

if final >= 7.0:
    print("Aprovado(a)! Parabéns.")
elif final >= 6.0:
    print("Recuperação")
else:
    print("Se fodeu kkkkkkkkk.")