# src/agent.py
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import argparse
from pathlib import Path

load_dotenv()

def load_job_description(file_path: str) -> str:
    return Path(file_path).read_text(encoding="utf-8").strip()

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Analisa uma vaga com LangChain + Groq.")
    parser.add_argument("--vaga", required=True, help="Caminho para o arquivo .txt da vaga")
    parser.add_argument("--perfil", default="", help="Caminho opcional para um .txt do perfil")
    args = parser.parse_args()

    job_text = load_job_description(args.vaga)
    profile_text = load_job_description(args.perfil) if args.perfil else ""
    print(analyze_job(job_description=job_text, candidate_profile=profile_text))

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
