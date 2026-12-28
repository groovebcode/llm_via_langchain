# Agente de IA para Análise de Vagas (LangChain + LLM)

**Data de início:** 28/12/2026  
**Data de conclusão:** —  
**Tempo total investido:** —  

## Objetivo

Criar um agente de IA que recebe a descrição de uma vaga e gera material útil para candidatura (bullets adaptados de currículo, perguntas de entrevista e checklist de requisitos), começando por um fluxo mínimo de prompt -> LLM -> resposta.

## Tecnologias usadas

- Python 3.x (`.venv`)
- LangChain (`langchain-core`, `langchain-groq`)
- `python-dotenv`
- Provedor LLM via API (ex.: Groq — free tier)

## Estrutura inicial

```text
.
├── src/
│   └── agent.py
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── Diario_de_Bordo.md