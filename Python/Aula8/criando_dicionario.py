#lista:
alunos = ["carlos", "Ana", "João"]
print(alunos[0])

#Dicionário
aluno = {
    "nome": "carlos",
    "idade": 20,
    "curso": "Desenvolvimento de sistemas"
}

print(aluno["nome"])
print(aluno["idade"])
print(aluno["curso"])

aluno["idade"] = 21
print(aluno)

#Chave não existente, o valor será adicionado
aluno = {
    "nome": "carlos",
    "idade": 20
}

aluno["curso"] = "Desenvolvimento de Sistemas"