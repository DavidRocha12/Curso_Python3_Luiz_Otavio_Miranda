"""
Fusão de Carrinhos (Atualização com Soma)

Dois amigos juntaram as compras de supermercado em um carrinho único. 
Você precisa somar os itens que se repetem e manter os itens exclusivos de cada um.

O que você deve fazer:
Crie um dicionário chamado carrinho_total juntando carrinho_a e carrinho_b. 
Se um item existir nos dois carrinhos, some as quantidades.
"""

carrinho_b = {"Feijão": 2, "Café": 1, "Leite": 2, "Açúcar": 1}
carrinho_a = {"Arroz": 2, "Feijão": 3, "Leite": 4}

carrinho_total = {}

# Estou adicionando o carrinho_a no carrinho_total
for item, valor in carrinho_a.items():
	carrinho_total[item] = valor

# Estou verificando se o que tem no carrinho total existe no carrinho_b, 
# se sim, soma os valores, se não adiciona o item ao carrinho total.
for item, valor in carrinho_b.items():
	if item in carrinho_total:
		carrinho_total[item] = carrinho_total[item] + valor
	else:
		carrinho_total[item] = valor

print(carrinho_total)

# Resultado esperado:
# {'Arroz': 2, 'Feijão': 5, 'Leite': 6, 'Café': 1, 'Açúcar': 1}