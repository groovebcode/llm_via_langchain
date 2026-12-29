import argparse
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def load_prompt(filename: str) -> str:
    return (PROMPTS_DIR / filename).read_text(encoding="utf-8").strip()


def load_text_file(file_path: str) -> str:
    return Path(file_path).read_text(encoding="utf-8").strip()


def build_llm(temperature: float = 0.2) -> ChatGroq:
    return ChatGroq(
        model=DEFAULT_MODEL,
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=temperature,
    )


def analyze_job(job_description: str, candidate_profile: str = "") -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", load_prompt("system.txt")),
        ("human", load_prompt("human.txt")),
    ])
    chain = prompt | build_llm(temperature=0.2) | StrOutputParser()
    return chain.invoke({
        "job_description": job_description,
        "candidate_profile": candidate_profile or "Não informado.",
    })


def run_agent(question: str) -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um assistente técnico objetivo e direto."),
        ("human", "{question}"),
    ])
    chain = prompt | build_llm(temperature=0.3) | StrOutputParser()
    return chain.invoke({"question": question})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analisa uma vaga com LangChain + Groq.")
    parser.add_argument("--vaga", required=True, help="Caminho para o arquivo .txt da vaga")
    parser.add_argument("--perfil", default="", help="Caminho opcional para um .txt do perfil")
    parser.add_argument(
        "--smoke",
        action="store_true",
        help="Roda um teste rápido de conectividade (ignora --vaga/--perfil)",
    )
    args = parser.parse_args()

    if args.smoke:
        print(run_agent("Explique em 3 linhas o que é um agente de IA."))
    else:
        job_text = load_text_file(args.vaga)
        profile_text = load_text_file(args.perfil) if args.perfil else ""
        print(analyze_job(job_description=job_text, candidate_profile=profile_text))