## 28/12/2026 (Segunda) — Projeto 2: Agente de IA Simples

**Horas trabalhadas:** *(preencher com o tempo real)*

### O que foi feito
- Criado repositório local (`D:\CODES\llm_via_langchain`), ambiente virtual `.venv` e estrutura inicial (`src/`, `README.md`, `Diario_de_Bordo.md`, `.gitignore`, `requirements.txt`).
- Instaladas dependências no `.venv` via `pip install -r requirements.txt` (antes da chave de API, sem impacto).
- Configurados `.env.example` (versionado) e `.env` com `GROQ_API_KEY` (ignorado via `.gitignore`).
- Commits separados seguindo Conventional Commits: `chore:` para `.env.example` e `feat:` para `src/agent.py` (com des staging prévio via `git restore --staged src/agent.py`).
- Criado `src/agent.py` com LangChain (`ChatPromptTemplate` + `ChatGroq` + `python-dotenv`) e validado o fluxo `prompt -> LLM -> resposta`.

### Problemas encontrados, dúvidas e soluções
1. **Flag `-m` duplicada no `git commit`**
   - **Dúvida:** por que usar dois `-m`?
   - **Resposta/Solução:** o primeiro `-m` define o título (assunto) e o segundo define o corpo detalhado; um `-m` já basta para commits simples.
2. **`.env` não aparecia no `git status` (e dúvida sobre `.env` vs `.env.example`)**
   - **Dúvida:** por que só `.env.example` aparecia e qual deles deve ser comitado?
   - **Resposta/Solução:** `.env.example` deve ir para o Git (template sem segredo); `.env` fica fora via `.gitignore` (confirmado com `git check-ignore -v .env`).
3. **Adição acidental de `src/agent.py` junto com `.env.example` no stage**
   - **Solução:** `git restore --staged src/agent.py` para separar os commits (`chore:` e `feat:`).
4. **Modelo inicial indisponível / sem acesso na Groq**
   - **Dúvida:** como obter uma "API própria" para `openai/gpt-oss-120b`?
   - **Resposta/Solução:** não há chave separada; usa-se a mesma `GROQ_API_KEY` trocando o parâmetro `model` no `ChatGroq`. Com `openai/gpt-oss-120b`, o teste `python src/agent.py` retornou resposta válida de 3 linhas. Tag prevista para o commit da troca: `fix:`.

### Aprendizados / Observações
- Credenciais ficam sempre no `.env` carregado em runtime (`load_dotenv()`), nunca hardcoded no código.
- Separar `chore:` (configuração), `feat:` (agente inicial) e `fix:` (ajuste de modelo) mantém o histórico legível.