compra = int(input("valor da compra: R$ "))

if compra < 100:
    compra = compra + 15
    print("Frete: R$ 15.00")
    print(f"Total: R$ {compra:.2f}")
else:
    print("Frete: R$ 0.00")
    print(f"Total: R$ {compra:.2f}")