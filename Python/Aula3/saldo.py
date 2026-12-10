saldo = float(input("Digite o seu saldo: "))
saque = float(input("Digite o valor do saque: "))

if saque <= saldo:
    saldo = saldo - saque

    print("Saque realizado!")
    print(f"Novo saldo {saldo:.2f}")
else:
    print("Saldo insuficiente.")