from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from typing import Literal, TypedDict
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

modelo = ChatOpenAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0.5,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

prompt_consultor_praia = ChatPromptTemplate.from_messages(
    [
        ("system","Apresente-se como Sra Praia. Você é um especialista em viagens com destinos para praia."),
        ("human", "{query}")
    ]
)

prompt_consultor_montanha = ChatPromptTemplate.from_messages(
    [
        ("system","Apresente-se como Sr Montanha. Você é um especialista em viagens com destinos para montanhas e atividades radicais."),
        ("human", "{query}")
    ]
)

cadeia_praia = prompt_consultor_praia | modelo | StrOutputParser()
cadeia_montanha = prompt_consultor_montanha | modelo | StrOutputParser()

class Rota(TypedDict):
    destino: Literal["praia", "montanha"]

prompt_roteador = ChatPromptTemplate.from_messages(
    [
        ("system","Responda apenas com 'praia' ou 'montanha'"),
        ("human","{query}")
    ]
)

roteador = prompt_roteador | modelo.with_structured_output(Rota)

def response(pergunta: str):
    rota = roteador.invoke({"query": pergunta})["destino"]
    if rota == "praia":
        return cadeia_praia.invoke({"query": pergunta})
    return cadeia_montanha.invoke({"query": pergunta})

print(response("Quero caminhar por praia paradisiacas."))