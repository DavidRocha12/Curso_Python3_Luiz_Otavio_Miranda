"""
Fechamento de Caixa (Dicionários Aninhados)

Você tem o registro de gastos de cada departamento de uma empresa, 
divididos por categoria de despesa. Você precisa saber quanto cada 
departamento gastou no total.

O que você deve fazer:
Crie um dicionário chamado total_departamentos contendo o nome de cada departamento 
e a soma total de todas as suas despesas.
"""

despesas = {
    "Marketing": {"Anuncios": 1500.0, "Design": 800.0, "Eventos": 1200.0},
    "TI": {"Servidores": 2200.0, "Software": 950.0, "Hardware": 1800.0},
    "RH": {"Treinamento": 600.0, "Recrutamento": 450.0}
}

total_departamentos = {}


for departamento, despesa in despesas.items():
    soma = 0
    for valor in despesa.values():
        soma += valor
    total_departamentos[departamento] = soma

print(total_departamentos)

# Resultado esperado:
# {'Marketing': 3500.0, 'TI': 4950.0, 'RH': 1050.0}