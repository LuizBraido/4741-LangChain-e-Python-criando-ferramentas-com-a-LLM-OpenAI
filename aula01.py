from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

numero_dias = 7
numero_criancas = 2
atividade = "outdoor activities"

prompt = f"Crie um roteiro de viagem de {numero_dias} dias, para uma familia com {numero_criancas} criancas, que gosta de {atividade}"

cliente = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

resposta = cliente.chat.completions.create(
    model="gemini-3.1-flash-lite-preview",
    messages=[
        {
            "role":"system",
            "content":"Você é um assistente de roteiro de viagens."
        },
        {
            "role":"user",
            "content":prompt
        }
    ]
)

resposta_em_texto = resposta.choices[0].message.content

print(resposta_em_texto)