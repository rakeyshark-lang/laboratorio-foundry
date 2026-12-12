
# ==========================================
# TESTE DE ALUCINAÇÃO — PIZZATOP
# Aula 1 — Microsoft AI-103
# ==========================================

# Dicionário com os preços cadastrados.
cardapio = {
    "pequena": 30.00,
    "media": 40.00,
    "grande": 50.00
}

# Informações que ainda não foram cadastradas.
informacoes_desconhecidas = [
    "vale-refeicao",
    "pix",
    "taxa de entrega",
    "prazo de entrega"
]

# Função para consultar o preço de uma pizza.
def consultar_preco(tamanho):

    # Verifica se o tamanho existe no cardápio.
    if tamanho in cardapio:

        # Retorna o preço cadastrado.
        return cardapio[tamanho]

    # Se não existir, informa que não conhece.
    else:
        return None

# Função para verificar informações desconhecidas.
def verificar_informacao(informacao):

    # Verifica se a informação está na lista.
    if informacao in informacoes_desconhecidas:

        # Orienta consultar a equipe.
        return "Preciso consultar a equipe."

    # Se não estiver na lista, não temos confirmação.
    else:
        return "Informação não cadastrada."



# Testes dos preços cadastrados.
print("=== TESTE DE PREÇOS ===")

print("Pizza pequena:", consultar_preco("pequena"))
print("Pizza média:", consultar_preco("media"))
print("Pizza grande:", consultar_preco("grande"))

# Teste de um tamanho não cadastrado.
print("\n=== TESTE DE INFORMAÇÃO DESCONHECIDA ===")

print("Pizza gigante:", consultar_preco("gigante"))


# ==========================================
# TESTES AUTOMÁTICOS
# ==========================================

print("=== TESTE DE ALUCINAÇÃO — PIZZATOP ===")

# Teste 1: preço conhecido.
assert consultar_preco("grande") == 50.00
print("[APROVADO] Preço da pizza grande.")

# Teste 2: tamanho desconhecido.
assert consultar_preco("gigante") is None
print("[APROVADO] Não inventou preço.")

# Teste 3: pagamento desconhecido.
assert verificar_informacao("pix") == "Preciso consultar a equipe."
print("[APROVADO] Não inventou forma de pagamento.")

# Teste 4: entrega desconhecida.
assert verificar_informacao("taxa de entrega") == "Preciso consultar a equipe."
print("[APROVADO] Não inventou taxa de entrega.")

print("=== TODOS OS TESTES CONCLUÍDOS ===")

