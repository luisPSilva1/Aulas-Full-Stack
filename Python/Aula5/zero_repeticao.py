numero = int(input("Digite um número: "))
soma = 0
contador = 1

while numero != 0:
    print(f"Você digitou: {numero}")
    soma = soma + numero
    contador = contador + 1

    numero = int(input("Digite outro número: "))

media = soma / contador    
print("Você digitou zero. Programa encerrado!")
print(f"Soma total: {soma}") 
print(f"Quantidade de números informados: {contador}")
print(f"A media dos valores é igual a: {media}")