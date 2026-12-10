notas = [7.5 , 8.0, 9.5, 6.0, 10.0]
print(notas)
print(len(notas))

print(sum(notas))
print(min(notas))
print(max(notas))
print(sum(notas)/len(notas))

for nota in notas:
    print(nota)

for nota in notas:
    if nota >= 7.0:
        print(f"Aprovado com nota {nota}")
    else:
        print(f"Reprovado com nota {nota}")