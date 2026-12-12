# ==========================================================
# AULA 2 - CHAT SIMULADO (espelha o chat_app.py da professora)
# Laboratório prático 8 - Módulo 1
#
# SIMULAÇÃO LOCAL. Não fala com Azure.
# Reaproveita (sem modificar):
#   - configuracao_agente.py -> configuracao + validar
#   - agente_simulado.py     -> consultar_preco/sabor/pagamento/entrega
# ==========================================================

# --- Bloco 1: imports (equivalente ao "import namespaces") ---
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

# Importa o agente sem disparar o input() do final do arquivo
with patch("builtins.input", return_value=""), redirect_stdout(StringIO()):
    import agente_simulado as agente

from configuracao_agente import configuracao, validar


# --- Bloco 2: inicializar cliente (equivalente ao "initialize the OpenAI client") ---
def inicializar_cliente():
    """Valida a configuração e devolve um 'cliente' simulado."""
    problemas = validar(configuracao)
    if problemas:
        print("Configuração com problemas:", problemas)
        return None

    print("\n=== CLIENTE SIMULADO INICIALIZADO ===")
    print("Modelo:", configuracao["modelo"])
    print("Endpoint:", "http://localhost/simulado/chat")
    print("Pesquisa web:", configuracao["pesquisa_web"])
    print("Arquivos de conhecimento:", configuracao["arquivos"])
    return configuracao


# --- Bloco 3: GetResponse (equivalente ao "GetResponse" da professora) ---
def obter_resposta(pergunta):
    """Recebe uma pergunta e devolve resposta usando as funções do agente."""
    p = pergunta.lower()

    # Abrir chamado
    if any(t in p for t in ["chamado", "reclamação", "reclamacao", "reclamar"]):
        nome_cliente = input("Qual é seu nome? ")
        problema = input("Qual é o problema? ")
        return agente.abrir_chamado(nome_cliente, problema)


    # Preços
    if any(t in p for t in ["preço", "preco", "quanto", "custa", "valor"]):
        for tamanho in ("pequena", "media", "média", "grande"):
            if tamanho in p:
                return agente.consultar_preco(tamanho)
        return "Temos pizzas pequena, média e grande. Qual você quer saber?"

    # Sabores
    if "sabor" in p:
        return "Os sabores são: calabresa, marguerita e frango com catupiry."

    # Pagamento -> usa a função existente
    if any(t in p for t in ["pagamento", "pagar", "cartão", "cartao", "pix"]):
        return agente.consultar_pagamento()

    # Entrega -> usa a função existente
    if any(t in p for t in ["entrega", "entregar", "delivery", "frete"]):
        return agente.consultar_entrega()

    # Saudação
    if any(t in p for t in ["oi", "olá", "ola", "bom dia", "boa tarde", "boa noite"]):
        return "Olá! Sou o assistente do Pizzatop. Posso informar preços e sabores."

    return "Não sei responder isso com as informações que tenho. Preciso consultar a equipe."


# --- Bloco 4: loop de chat (equivalente a rodar o app) ---
def main():
    print("\n=== PIZZATOP - CHAT SIMULADO ===")
    print("Digite 'sair' para encerrar.\n")

    cliente = inicializar_cliente()
    if cliente is None:
        return

    while True:
        try:
            pergunta = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEncerrando.")
            break

        if pergunta.lower() in ("sair", "exit", "quit"):
            print("Até logo!")
            break
        if not pergunta:
            continue

        print(f"Pizzatop: {obter_resposta(pergunta)}\n")


if __name__ == "__main__":
    main()