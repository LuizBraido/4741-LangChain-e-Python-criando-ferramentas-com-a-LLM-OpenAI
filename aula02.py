from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from pydantic import Field, BaseModel
from dotenv import load_dotenv
from langchain.globals import set_debug
import os

set_debug(True)

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

class Destino(BaseModel):
    cidade: str = Field("A cidade recomendada para visitar")
    motivo: str = Field("Motivo pelo qual é interessante visitar")

parseador = JsonOutputParser(pydantic_object=Destino)

prompt_cidade = PromptTemplate(
    template="""
    Sugira uma cidade dado o meu interesse por {interesse}.
    {formato_de_saida}
    """,
    input_variables=["interesse"],
    partial_variables={"formato_de_saida": parseador.get_format_instructions()}
)

modelo = ChatOpenAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0.5,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

cadeia = prompt_cidade | modelo | parseador

resposta = cadeia.invoke(
    {
    "interesse": "outdoor activities"
    }
)

print(resposta)