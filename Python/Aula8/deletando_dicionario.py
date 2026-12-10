aluno = {
    "nome": "Carlos",
    "idade": 20,
    "cidade": "Belém"
}

del aluno["idade"]

print(aluno)

# Podemos excluir um item do dicionário usando o método pop()
aluno = {
    "nome": "Carlos",
    "idade": 20,
    "cidade": "Belém",
}
aluno.pop("idade")

print(aluno)