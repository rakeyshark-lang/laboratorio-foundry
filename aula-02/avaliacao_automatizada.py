from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

with patch("builtins.input", return_value=""), redirect_stdout(StringIO()):
    import agente_simulado as agente

casos = [
    ("Preço da pequena", agente.consultar_preco("Pequena"), "30,00"),
    ("Preço da média", agente.consultar_preco("Média"), "40,00"),
    ("Tamanho inexistente", agente.consultar_preco("Gigante"), "consultar nossa equipe"),
    ("Pagamento", agente.consultar_pagamento(), "consultar a equipe"),
    ("Entrega", agente.consultar_entrega(), "consultar a equipe"),
    ("Sabor existente", agente.consultar_sabor("Calabresa"), "Sim!"),
    ("Sabor inexistente", agente.consultar_sabor("Portuguesa"), "não temos"),
]

aprovados = 0

for nome, resposta, esperado in casos:
    if esperado in str(resposta):
        resultado = "APROVADO"
        aprovados += 1
    else:
        resultado = "REPROVADO"

    print(f"{resultado} - {nome}")
    print(f"  Resposta: {resposta}")

nota = aprovados / len(casos) * 100
print(f"\nAcertos: {aprovados} de {len(casos)}")
print(f"Nota: {nota:.1f}%")