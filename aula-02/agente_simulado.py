
# ==========================================
# AULA 2 - AGENTE PIZZATOP SIMULADO
# Primeira etapa: localizar os arquivos
# ==========================================

from pathlib import Path
import re
import unicodedata

# Descobre a pasta onde este programa está salvo.
PASTA_ATUAL = Path(__file__).resolve().parent

# Localiza as instruções e o cardápio.
ARQUIVO_AGENTE = PASTA_ATUAL.parent / "aula-01" / "agentes" / "pizzatop.txt"

ARQUIVO_CARDAPIO = PASTA_ATUAL.parent / "aula-01" / "conhecimentos" / "cardapio.txt"

# Confere se os dois arquivos existem.
print("Instruções encontradas:", ARQUIVO_AGENTE.exists())
print("Cardápio encontrado:", ARQUIVO_CARDAPIO.exists())


# Lê o conteúdo das instruções do agente.
INSTRUCOES = ARQUIVO_AGENTE.read_text(encoding="utf-8")

# Lê o conteúdo do cardápio.
CARDAPIO = ARQUIVO_CARDAPIO.read_text(encoding="utf-8")

print("\n=== INSTRUÇÕES DO PIZZATOP ===")
print(INSTRUCOES)

print("\n=== CARDÁPIO DO PIZZATOP ===")
print(CARDAPIO)


# Extrai os tamanhos e preços do cardápio.
def extrair_precos(texto):
    precos = {}

    padrao = r"(Pequena|Média|Grande):\s*R\$\s*(\d+,\d{2})"

    resultados = re.findall(padrao, texto, re.IGNORECASE)

    for tamanho, valor in resultados:
        tamanho = unicodedata.normalize("NFKD", tamanho)
        tamanho = tamanho.encode("ASCII", "ignore").decode("utf-8").lower()
     
        valor = float(valor.replace(",", "."))

        precos[tamanho] = valor

    return precos


# Testa a extração dos preços.
PRECOS = extrair_precos(CARDAPIO)

print("\n=== PREÇOS EXTRAÍDOS ===")
print(PRECOS)


# Extrai os sabores disponíveis no cardápio.
def extrair_sabores(texto):
    sabores = [
        "calabresa",
        "marguerita",
        "frango com catupiry"
    ]

    sabores_encontrados = []

    for sabor in sabores:
        if sabor in texto.lower():
            sabores_encontrados.append(sabor)

    return sabores_encontrados


# Testa a extração dos sabores.
SABORES = extrair_sabores(CARDAPIO)

print("\n=== SABORES DISPONÍVEIS ===")
print(SABORES)

import unicodedata
# Consulta o preço de um tamanho de pizza.
def consultar_preco(tamanho):
    tamanho = unicodedata.normalize("NFKD", tamanho).encode("ASCII", "ignore").decode("utf-8").lower().strip()
    if not tamanho or tamanho == "nao informado":
        return "Por favor, informe o tamanho da pizza."
    nomes_tamanhos = {
        "pequena": "pequena",
        "media": "média",
        "grande": "grande"
    }
    if tamanho in PRECOS:
        valor = format(PRECOS[tamanho], ".2f").replace(".", ",")
        nome_exibicao = nomes_tamanhos[tamanho]
        return f"O tamanho {nome_exibicao} custa R$ {valor}."

    return f"Desculpe, ainda não temos o tamanho {tamanho} disponível. Vou consultar nossa equipe para confirmar essa informação."


# Consulta as formas de pagamento.
def consultar_pagamento():
    if "Informação não cadastrada." in CARDAPIO:
        return "As formas de pagamento não estão cadastradas. Preciso consultar a equipe."

        
# Consulta as informações de entrega.
def consultar_entrega():
    if "não cadastrados." in CARDAPIO:
        return "As informações de entrega não estão cadastradas. Preciso consultar a equipe."

# Verifica se o sabor solicitado existe.
def consultar_sabor(sabor):
    sabor = sabor.lower().strip()

    if not sabor or sabor == "não informado":
        return "Por favor, informe o sabor da pizza."

    if sabor in SABORES:
        return f"Sim! Temos pizza de {sabor}."

    return f"Desculpe, não temos o sabor {sabor} cadastrado no momento. Vou consultar nossa equipe para confirmar essa informação."

# Realiza o atendimento inicial do pedido.
def atender_pedido(tamanho, sabor, nome="cliente"):
    resposta_preco = consultar_preco(tamanho)
    resposta_sabor = consultar_sabor(sabor)

    #return resposta_preco + "\n" + resposta_sabor
    return (
    f"Olá, {nome}! Que bom receber você na Pizzatop!\n"
    "Vamos conferir seu pedido:\n"
    f"{resposta_preco}\n"
    f"{resposta_sabor}\n"
    "Obrigado por escolher a Pizzatop!"
)

# Atendimento interativo: recebe os dados digitados pelo cliente.
print("\n=== NOVO PEDIDO ===")
nome_cliente = input("Qual é o seu nome? ").strip().title()

if not nome_cliente:
    nome_cliente = "Cliente"
tamanho_cliente = input("Qual tamanho de pizza deseja? ").strip()

if not tamanho_cliente:
    tamanho_cliente = "não informado"
sabor_cliente = input("Qual sabor de pizza deseja? ").strip()

if not sabor_cliente:
    sabor_cliente = "não informado"


# ==========================================
# AULA 10 - FUNCTION: ABRIR CHAMADO
# Simulação local, sem sistema externo
# ==========================================

def abrir_chamado(nome_cliente, problema):
    # Verifica se os dados foram informados.
    if not nome_cliente or not problema:
        return "Não foi possível abrir o chamado. Informe o nome e o problema."

    # Cria o registro do chamado.
    chamado = {
        "cliente": nome_cliente,
        "problema": problema,
        "status": "Aberto"
    }

    # Devolve o chamado criado.
    return chamado



print("\n=== TESTE DE ATENDIMENTO ===")
print(consultar_preco("Pequena"))
print(consultar_preco("Média"))
print(consultar_preco("Gigante"))
print(consultar_pagamento())
print(consultar_entrega())
print(consultar_sabor("Calabresa"))
print(consultar_sabor("Marguerita"))
print(consultar_sabor("Portuguesa"))
print("\n=== ATENDIMENTO COMPLETO ===")
print(atender_pedido("Grande", "Calabresa"))
print(atender_pedido("Pequena", "Portuguesa"))
print(atender_pedido(tamanho_cliente, sabor_cliente, nome_cliente))
