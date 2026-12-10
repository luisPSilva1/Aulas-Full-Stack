print("=" * 40)
print("Compra de computadores")
print("=" * 40)

nome = input("Nome do cliente: ")
valor_computador = float(input("Valor do computador: R$ "))
quantidade = int(input("Quantidade de computadores: "))
frete = float(input("Valor do frete: R$ "))
desconto = float(input("Desconto (%): "))

subtotal = valor_computador * quantidade
valor_desconto = subtotal * desconto / 100
total = subtotal - valor_desconto + frete
valor_por_computador = total / quantidade

print("=" * 40)
print("             RESUMO DA COMPRA")
print("=" * 40)

print(f"Cliente: {nome}")
print(f"Quantidade: {quantidade}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R${valor_desconto:.2f}")
print(f"Frete {frete:.2f}")
print(f"Total de compra: R$ {total:.2f}")
print(f"Valor médio por computador: R$ {valor_por_computador:.2f}")