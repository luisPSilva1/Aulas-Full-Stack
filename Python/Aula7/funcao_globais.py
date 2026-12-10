nome = "Luís"

def saudacao():
    #Variável local
    mensagem = f"Ola {nome}!"
    return mensagem

def somar(a, b):
    resultado = a + b
    return resultado

#Chamando as funções
print(saudacao())

total = somar(5, 3)
print(f"Resultado da soma: {total}")