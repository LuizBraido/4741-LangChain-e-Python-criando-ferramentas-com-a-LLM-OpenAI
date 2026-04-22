from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

numero_dias = 7
numero_criancas = 2
atividade = "outdoor activities"

modelo_de_prompt = PromptTemplate(
    template="""
    Crie um roteiro de viagem de {dias} dias,
    para uma familia com {numero_criancas} criancas,
    que gostam de {atividade}"""
)

prompt = modelo_de_prompt.format(
    dias=numero_dias,
    numero_criancas=numero_criancas,
    atividade=atividade
)

print("Prompt:\n", prompt)

modelo = ChatOpenAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0.5,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

resposta = modelo.invoke(prompt)
print(resposta.content)