#Solicite três medidas de lados e verifique se elas podem formar um triângulo. 
#Para formar um triângulo, cada lado deve ser menor que a soma dos outros dois, e todos devem ser positivos. 
#Se for válido, classifique-o como: 
#• Equilátero: os três lados iguais. 
#• Isósceles: exatamente dois lados iguais. 
#• Escaleno: os três lados diferentes. 

ladoA = int(input("Digite o valor do primeiro lado: "))
ladoB = int(input("Digite o valor do segundo lado: "))
ladoC = int(input("Digite o valor do terceiro lado: "))

if ladoA <= 0 or ladoB <= 0 or ladoC <= 0:
    print("As medidas devem ser positivas.")

elif ladoA >= ladoB + ladoC or ladoB >= ladoA + ladoC or ladoC >= ladoA + ladoB:
    print("Essas medidas não formam um triângulo.")

elif ladoA == ladoB and ladoB == ladoC:
    print("Triângulo equilátero")

elif ladoA == ladoB or ladoB == ladoC or ladoA == ladoC:
    print("Triângulo isosceles.")
    
else:
    print("Triângulo escaleno.")