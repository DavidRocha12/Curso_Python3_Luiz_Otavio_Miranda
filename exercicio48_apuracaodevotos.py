"""
Apuração de Votos (Contagem de Frequência)
Uma urna eletrônica registrou os votos de uma eleição
de representante de turma em uma lista. Alguns alunos 
votaram em branco ("Branco"). Você precisa contabilizar 
quantos votos cada opção recebeu.

O que você deve fazer:
Crie uma função chamada apurar_votos(lista_votos) que 
receba a lista abaixo e retorne um dicionário mostrando 
o total de votos de cada candidato (incluindo "Branco").
"""

urna = [
    "Mariana", "Lucas", "Mariana", "Branco", "Pedro",
    "Lucas", "Mariana", "Pedro", "Mariana", "Branco"
]

def apurar_votos(lista_votos):
    votos_apurados = {}
    for votos in lista_votos:
        if votos not in votos_apurados:
            votos_apurados[votos] = 1
        else:
            votos_apurados[votos] = votos_apurados[votos] + 1
    return votos_apurados


resultados = apurar_votos(urna)
print(resultados)

# Teste seu código:
# Saída esperada: {'Mariana': 4, 'Lucas': 2, 'Branco': 2, 'Pedro': 2}