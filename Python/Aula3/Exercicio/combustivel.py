gasolina = float(input("Digite a quantidade de combustível: "))
distancia = float(input("Digite a distância de km percorrida: "))

consumoMedio = gasolina / distancia

if consumoMedio <= 12:
    print("Consumo de combustível alto")
elif consumoMedio <= 15:
    print("Consumo normal de combustível")
else:
    print("consumo de combustível baixo")