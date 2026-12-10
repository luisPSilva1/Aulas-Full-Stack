clima = int(input("Digite a temperatura ambiente: "))

if clima < 18:
    print("O Clima está frio!")
elif clima >= 18 and clima <= 29:
    print("O Clima está agradável!")
else:
    print("O clima está muito quente!")