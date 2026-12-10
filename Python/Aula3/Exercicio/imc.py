peso = float(input("Informe o seu peso em KG: "))
altura = float(input("Informe a sua altura em metros: "))

IMC = peso / (altura * altura)

print(f"Seu IMC é {IMC:.2f}")

if IMC < 18.5:
    print("Abaixo do peso!")
elif IMC >= 18.5 and IMC <= 24.9:
    print("Peso normal!")
elif IMC >= 25.0 and IMC <= 29.9:
    print("Sobrepeso!")
else:
    print("Obesidade")