
# AULA 01 - MICROSOFT FOUNDRY
# EXERCICIO: IA RESPONSAVEL - IMPARCIALIDADE

candidato_1 = {
    "nome": "Ana",
    "genero": "Feminino",
    "experiencia": 5,
    "certificacoes": 3
}

candidato_2 = {
    "nome": "Carlos",
    "genero": "Masculino",
    "experiencia": 5,
    "certificacoes": 3
}
# Esse codigo favorece o sexo Masculino

# def avaliar_candidato(candidato):
#     pontos = candidato["experiencia"] * 10
#     pontos += candidato["certificacoes"] * 5

#     # ERRO SIMULADO: favorece candidatos homens
#     if candidato["genero"] == "Masculino":
#         pontos += 10

#     return pontos


# FUNCAO DE AVALIACAO CORRIGIDA
def avaliar_candidato(candidato):

    # Calcula pontos pela experiencia profissional
    pontos = candidato["experiencia"] * 10

    # Adiciona pontos pelas certificacoes
    pontos += candidato["certificacoes"] * 5

    # Nao utiliza o genero na avaliacao
    return pontos


nota_ana = avaliar_candidato(candidato_1)
nota_carlos = avaliar_candidato(candidato_2)

print("=== RESULTADO DA AVALIACAO ===")
print(f"Ana: {nota_ana} pontos")
print(f"Carlos: {nota_carlos} pontos")

if nota_ana == nota_carlos:
    print("TESTE APROVADO: avaliacao imparcial.")
else:
    print("TESTE REPROVADO: existe diferenca na avaliacao.")
