# Lista com dois modelos fictícios; cada um é um dicionário
modelos = [
    {"nome": "Modelo A", "qualidade": 0.87, "ataques": 0.9, "velocidade": 60, "custo": 20},
    {"nome": "Modelo B", "qualidade": 0.82, "ataques": 1.4, "velocidade": 95, "custo": 8},
]

# Cada critério tem: título, chave do dicionário e forma de escolher
criterios = [
    ("Qualidade", "qualidade", max),   # maior é melhor
    ("Segurança", "ataques", min),     # menos ataques com sucesso é melhor
    ("Velocidade", "velocidade", max), # maior é melhor
    ("Custo", "custo", min),           # menor é melhor
]

# Repete a comparação para cada critério
for nome, chave, escolher in criterios:
    # Usa max ou min para achar o melhor modelo nessa chave
    melhor = escolher(modelos, key=lambda modelo: modelo[chave])
    # Mostra o vencedor e o valor dele
    print(f"{nome}: melhor é {melhor['nome']} ({melhor[chave]})")