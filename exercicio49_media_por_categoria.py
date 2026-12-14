"""
Média por Categoria (Agrupar e Calcular)

Você tem uma lista de produtos com suas respectivas categorias
e preços. Você precisa descobrir o preço médio de cada categoria.

O que você deve fazer:
Crie um dicionário chamado media_por_categoria contendo o nome
de cada categoria e a média de preço dos produtos pertencentes a
ela. (Você pode fazer isso criando uma estrutura intermediária
para agrupar os preços antes de calcular a média).
"""

produtos = [
    {"nome": "Camisa", "categoria": "Roupas", "preco": 80.0},
    {"nome": "Tênis", "categoria": "Calcados", "preco": 200.0},
    {"nome": "Calça", "categoria": "Roupas", "preco": 120.0},
    {"nome": "Meia", "categoria": "Roupas", "preco": 40.0},
    {"nome": "Chinelo", "categoria": "Calcados", "preco": 50.0},
]

contador = {}
soma = {}
for categoria in produtos:
    tipos = categoria["categoria"]
    valor = categoria["preco"]
    if tipos not in contador:
        contador[tipos] = 1
        soma[tipos] = valor
    else:
        contador[tipos] = contador[tipos] + 1
        soma[tipos] = soma[tipos] + valor


media_por_categoria = {}
for item, valores in soma.items():
    divisores = contador[item]
    media_por_categoria[item] = valores/ divisores

print(media_por_categoria)

# Saída esperada:
# {'Roupas': 80.0, 'Calcados': 125.0}
