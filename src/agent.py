# src/agent.py
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()


def run_agent(question: str) -> str:
    llm = ChatGroq(
        #model="llama-3.3-70b-versatile",
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.3,
    )
    prompt = ChatPromptTemplate.from_messages([
        #("system", "Você é um assistente técnico objetivo e direto."),
        #("human", "{question}"),
        ("system", load_prompt("system.txt")),
        ("human", load_prompt("human.txt")),
    ])
    chain = prompt | llm
    return chain.invoke({"question": question}).content


if __name__ == "__main__":
    print(run_agent("Explique em 3 linhas o que é um agente de IA."))
