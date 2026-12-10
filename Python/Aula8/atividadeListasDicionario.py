alunos = [
    {
        "nome": "Ana",
        "idade": 18,
        "curso": "Desenvolvimento de Sistemas"
    },
    {
        "nome": "Carlos",
        "idade": 20,
        "curso": "Redes de Computadores"
    },
    {
        "nome": "Mariana",
        "idade": 19,
        "curso": "Desenvolvimento de Sistemas"
    }
]

print(alunos[1]["idade"]) # Acessando a idade do segundo aluno
print(alunos[2]["curso"]) # Acessando o curso do terceiro aluno

alunos[1]["curso"] = "Desenvolvimento de Sistemas" # Alterando o curso do segundo aluno

print(alunos[1])

novo_aluno = {
    "nome": "João",
    "idade": 22,
    "curso": "Banco de Dados"
}

alunos.append(novo_aluno)
print(alunos) # Mostrando a lista de alunos atualizada