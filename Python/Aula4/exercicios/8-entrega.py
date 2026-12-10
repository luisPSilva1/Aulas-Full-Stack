compra = float(input("Valor da compra: R$ "))
regiao= input("Regiaõ (central/periferica): ").lower()

if compra <= 0:
    print("Valor de compra inválido.")

elif regiao != "central" and regiao != "periferica":
    print("Região inválida")

elif compra >= 200:
    frete = 0
    print("Você ganhou frete grátis!")
    print(f"Frete: R${frete:.2f}")
    print(f"Total: R${compra + frete:.2f}")

elif regiao == "central":
    frete = 10
    print(f"Frete: R${frete:.2f}")
    print(f"Total: R${compra + frete:.2f}")

else:
    frete = 20
    print(f"Frete: R${frete:.2f}")
    print(f"Total: R${compra + frete:.2f}")