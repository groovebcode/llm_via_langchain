## 28/12/2026 (Segunda) — Projeto 2: Agente de IA Simples

**Horas trabalhadas:** *(preencher com o tempo real)*

### O que foi feito
- Criado repositório local do projeto, ambiente virtual `.venv` e estrutura inicial (`src/`, `README.md`, `Diario_de_Bordo.md`, `.gitignore`, `requirements.txt`).
- Instaladas dependências no `.venv` via `pip install -r requirements.txt` antes da configuração da chave de API (sem impacto).
- Configurados `.env.example` (versionado) e `.env` com `GROQ_API_KEY` (ignorado via `.gitignore`, verificado com `git check-ignore -v .env`).
- Commits separados seguindo Conventional Commits: `chore:` para `.env.example` e `feat:` para `src/agent.py` (com remoção do staging prévio via `git restore --staged src/agent.py`).
- Criado `src/agent.py` com LangChain (`ChatPromptTemplate` + `ChatGroq` + `python-dotenv`) e validado o fluxo `prompt -> LLM -> resposta`.

### Problemas encontrados e como resolveu
1. **Flag `-m` duplicada no `git commit`**
   - **Causa/Dúvida:** dúvida sobre o motivo de dois `-m` no comando.
   - **Solução:** o primeiro `-m` define o título (assunto) e o segundo define o corpo detalhado; um `-m` já atende commits simples.
2. **`.env` ausente no `git status` e dúvida sobre `.env` vs `.env.example`**
   - **Causa/Dúvida:** incerteza sobre qual arquivo deve ir para o Git e por que só `.env.example` aparecia.
   - **Solução:** `.env.example` fica versionado (template sem segredo); `.env` permanece ignorado pelo `.gitignore`.
3. **Staging acidental de `src/agent.py` junto com `.env.example`**
   - **Solução:** `git restore --staged src/agent.py` para manter os commits separados (`chore:` e `feat:`).
4. **Modelo inicial indisponível / sem acesso na Groq**
   - **Causa/Dúvida:** dúvida sobre obter chave própria para `openai/gpt-oss-120b`.
   - **Solução:** não há chave separada; utiliza-se a mesma `GROQ_API_KEY` alterando o parâmetro `model` no `ChatGroq`. Com `openai/gpt-oss-120b`, `python src/agent.py` retornou resposta válida de 3 linhas (commit de correção planejado com tag `fix:`).

### Aprendizados / Observações
- Credenciais devem ficar sempre em `.env` carregado em runtime (`load_dotenv()`), nunca hardcoded.
- Evitar caminhos absolutos locais no diário reduz exposição desnecessária de estrutura/ambiente em repositórios públicos.