# Ferramenta para esconder os textos impressos
from contextlib import redirect_stdout
# Cria um "papel de rascunho" na memória
from io import StringIO
# Ferramenta para substituir uma função temporariamente
from unittest.mock import patch

# Carrega o agente: o input() responde vazio e os textos ficam escondidos
with patch("builtins.input", return_value=""), redirect_stdout(StringIO()):
    import agente_simulado as agente

# Lista com as respostas que serão avaliadas
respostas = [
    agente.consultar_preco("Média"),       # preço cadastrado
    agente.consultar_sabor("Portuguesa"),  # sabor não cadastrado
    agente.consultar_pagamento(),          # informação não cadastrada
]

# Lista vazia para guardar as suas notas
notas = []

# Repete o bloco abaixo para cada resposta
for resposta in respostas:
    # Mostra a resposta do agente
    print(f"\nResposta: {resposta}")
    # A nota começa vazia
    nota = ""
    # Repete a pergunta até a nota ser de 1 a 5
    while nota not in ["1", "2", "3", "4", "5"]:
        # Lê a nota digitada e remove os espaços das pontas
        nota = input("Sua nota de 1 a 5: ").strip()
    # Converte o texto em número e guarda na lista
    notas.append(int(nota))

# Média: soma das notas dividida pela quantidade
media = sum(notas) / len(notas)
# Mostra a média com uma casa decimal
print(f"\nMédia da avaliação manual: {media:.1f} de 5")