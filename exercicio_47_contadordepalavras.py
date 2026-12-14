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

def contar_palavras(lista):
	palavra_dicionario = {}
	for palavra in lista:
		if palavra in palavra_dicionario:
			palavra_dicionario[palavra] = palavra_dicionario[palavra] + 1
		else:
			palavra_dicionario[palavra] = 1
	return palavra_dicionario
		

print(contar_palavras(palavras))

# Teste seu código:
# Saída esperada: {'python': 3, 'java': 2, 'c': 2, 'ruby': 1}
