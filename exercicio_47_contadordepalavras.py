"""
Contador de Palavras (Frequência)

Você recebeu uma lista com várias palavras repetidas e precisa criar 
um relatório de frequência dizendo quantas vezes cada palavra aparece.

O que você deve fazer:

Crie uma função chamada contar_palavras(lista) que receba a lista abaixo 
e retorne um dicionário onde a chave é a palavra e o valor é a quantidade 
de vezes que ela apareceu.
"""

palavras = ["python", "java", "python", "c", "python", "java", "ruby", "c"]

contar_palavras = {}
soma = 0
for n, letra in enumerate(palavras):
	if letra not in contar_palavras:
		if palavras[n] == letra:
			soma += 1
		contar_palavras[letra] = contar_palavras[letra] + soma
	else:
		contar_palavras[letra] = soma

print(contar_palavras)

# Teste seu código:
# resultado = contar_palavras(palavras)
# print(resultado)
# Saída esperada: {'python': 3, 'java': 2, 'c': 2, 'ruby': 1}
