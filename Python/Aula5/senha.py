n = int(input("Quantos valores deseja informar? "))

dentro = 0
fora = 0

for i in range (n):
    x = int(input("Digite um valor: "))

    if x >= 10 and x <= 20:
        dentro = dentro + 1
    else:
        fora = fora + 1

print(f"{dentro} dentro")
print(f"{fora} fora")