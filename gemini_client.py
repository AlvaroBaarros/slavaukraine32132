import google.generativeai as genai
from dotenv import load_dotenv
import os

# Carregar chave do .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Chave da API Gemini não encontrada. Verifique o arquivo .env")

# Configurar cliente Gemini
genai.configure(api_key=API_KEY)

# Função para gerar resposta
def gerar_resposta(prompt: str, modelo="gemini-1.5-flash"):
    model = genai.GenerativeModel(modelo)
    response = model.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    pergunta = input("Digite um prompt para o Gemini: ")
    resposta = gerar_resposta(pergunta)
    print("\n🤖 Resposta do Gemini:\n")
    print(resposta)
