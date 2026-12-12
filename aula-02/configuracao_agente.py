
# ========================= 2º Simulação =========================

# configuracao_agente.py
# Simulação da tela de configuração do modelo (Aula 2 - Laboratório Prático)
# Atenção: é uma simulação. Não existe modelo de IA real aqui.

import os

configuracao = {
    "modelo": "modelo-simulado",
    "tipo_implantacao": "global",
    "esforco": "baixo",
    "max_tokens": 200,
    "pesquisa_web": False,
    "pesquisa_arquivos": True,
    "arquivos": ["../aula-01/conhecimentos/cardapio.txt"],
    #"arquivos": ["../aula-01/conhecimentos/cardapio-errado.txt"],
    "data_de_corte": "2025-06-01",
}

ESFORCOS_VALIDOS = ["baixo", "alto", "muito alto"]


def arquivos_faltando(config):
    pasta_do_script = os.path.dirname(os.path.abspath(__file__))
    faltando = []
    for caminho in config["arquivos"]:
        caminho_completo = os.path.join(pasta_do_script, caminho)
        if not os.path.exists(caminho_completo):
            faltando.append(caminho)
    return faltando


def validar(config):
    erros = []
    if config["esforco"] not in ESFORCOS_VALIDOS:
        erros.append("esforço inválido")
    if config["max_tokens"] <= 0:
        erros.append("max_tokens deve ser maior que zero")
    if config["pesquisa_arquivos"] and not config["arquivos"]:
        erros.append("pesquisa de arquivos ligada, mas sem arquivos")
    for caminho in arquivos_faltando(config):
        erros.append(f"arquivo não encontrado: {caminho}")
    return erros


def mostrar(config):
    print("=== Configuração do agente ===")
    for chave, valor in config.items():
        print(f"{chave}: {valor}")


mostrar(configuracao)
problemas = validar(configuracao)
if problemas:
    print("PROBLEMAS:", problemas)
else:
    print("Configuração válida.")










# ========================= 1º Simulação =========================


# # configuracao_agente.py
# # Simulação da tela de configuração do modelo (Aula 2 - Laboratório Prático)
# # Atenção: é uma simulação. Não existe modelo de IA real aqui.

# configuracao = {
#     "modelo": "modelo-simulado",
#     "tipo_implantacao": "global",
#     "esforco": "baixo",
#     "max_tokens": 200,
#     "pesquisa_web": False,
#     "pesquisa_arquivos": True,
#     "arquivos": [],
#     "data_de_corte": "2025-06-01",
# }

# # configuracao = {
# #     "modelo": "modelo-simulado",
# #     "tipo_implantacao": "global",
# #     "esforco": "medio",
# #     "max_tokens": 0,
# #     "pesquisa_web": False,
# #     "pesquisa_arquivos": True,
# #     "arquivos": ["../aula-01/conhecimentos/cardapio.txt"],
# #     "data_de_corte": "2025-06-01",
# # }


# ESFORCOS_VALIDOS = ["baixo", "alto", "muito alto"]


# def validar(config):
#     erros = []
#     if config["esforco"] not in ESFORCOS_VALIDOS:
#         erros.append("esforço inválido")
#     if config["max_tokens"] <= 0:
#         erros.append("max_tokens deve ser maior que zero")
#     if config["pesquisa_arquivos"] and not config["arquivos"]:
#         erros.append("pesquisa de arquivos ligada, mas sem arquivos")
#     return erros


# def mostrar(config):
#     print("=== Configuração do agente ===")
#     for chave, valor in config.items():
#         print(f"{chave}: {valor}")


# mostrar(configuracao)
# problemas = validar(configuracao)
# if problemas:
#     print("PROBLEMAS:", problemas)
# else:
#     print("Configuração válida.")