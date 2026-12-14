"""
Auditoria de Acessos (Dicionários Aninhados + Filtro)

Você tem um registro de tentativas de login de vários usuários em um sistema.
Cada usuário tem um dicionário interno com o número de tentativas falhas e o
status atual da conta.

O que você deve fazer:

Percorra o dicionário logs_acesso. Para qualquer usuário que tenha 3 ou mais tentativas falhas,
mude o "status" dele para "Bloqueado" diretamente no dicionário original. Ao final, retorne
(ou guarde em uma lista) apenas os nomes dos usuários que foram bloqueados nesta rodada.
"""

logs_acesso = {
    "ana.silva": {"tentativas_falhas": 1, "status": "Ativo"},
    "carlos.souza": {"tentativas_falhas": 4, "status": "Ativo"},
    "bia.lima": {"tentativas_falhas": 3, "status": "Ativo"},
    "pedro.rocha": {"tentativas_falhas": 0, "status": "Ativo"},
}

bloqueados = []

for cliente in logs_acesso:
    acesso = logs_acesso[cliente]
    if acesso["tentativas_falhas"] >= 3:
        acesso["status"] = "Bloqueado"
        bloqueados.append(cliente)

print(bloqueados)
print(logs_acesso)
# Saída esperada:
# print(bloqueados) -> ['carlos.souza', 'bia.lima']
# E no dicionário logs_acesso, carlos.souza e bia.lima devem estar com "status": "Bloqueado"
