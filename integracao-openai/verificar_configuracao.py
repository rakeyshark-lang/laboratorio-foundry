import os
from dotenv import load_dotenv

# Carrega as configurações do arquivo .env
load_dotenv()

# Lê as configurações sem mostrar a chave
chave_api = os.getenv("OPENAI_API_KEY")
modelo = os.getenv("OPENAI_MODEL")

print("=== VERIFICAÇÃO OPENAI ===")

if chave_api:
    print("Chave API: configurada")
else:
    print("Chave API: não configurada")

if modelo:
    print("Modelo: configurado")
else:
    print("Modelo: não configurado")