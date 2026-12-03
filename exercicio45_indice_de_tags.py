"""
    Índice de Tags (Dicionário Reverso)

Você tem um dicionário onde cada chave é o título de um artigo de blog 
e o valor é o assunto principal dele. Você precisa criar um índice agrupando 
os títulos por assunto.

O que você deve fazer:

Crie o dicionário indice_assuntos, onde cada chave é um assunto 
e o valor é uma lista com os títulos dos artigos daquele assunto.
"""

artigos = {
    "Aprendendo Listas": "Python",
    "Flexbox na Prática": "CSS",
    "Dicionários Avançados": "Python",
    "Consultas Básicas": "SQL",
    "Grid Layout": "CSS",
    "Funções e Closures": "Python"
}

indice_assuntos = {}
for titulo, assunto in artigos.items():
    indice_assuntos[assunto] = [titulo]


print(indice_assuntos)

# Resultado esperado:
# {
#     'Python': ['Aprendendo Listas', 'Dicionários Avançados', 'Funções e Closures'],
#     'CSS': ['Flexbox na Prática', 'Grid Layout'],
#     'SQL': ['Consultas Básicas']
# }