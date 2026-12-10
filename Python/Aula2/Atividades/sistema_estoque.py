produtoNome = input("Digite o nome do produto: ")
quantEstoque = int(input("Digite a quantidade em estoque: "))
preco = float(input("Digite o preço unitário: "))

print(type(produtoNome))
print(type(quantEstoque))
print(type(preco))

print(f"O nome do produto é {produtoNome}, tem {quantEstoque} unidade(s) em estoque e seu valor é {preco:.2f} reais!")