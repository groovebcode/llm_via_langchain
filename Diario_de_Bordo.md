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

---

## 29/12/2026 (Terça) — Projeto 2: Agente de IA Simples

**Horas trabalhadas:** *(preencher com o tempo real — meta do roadmap: 4h)*

### O que foi feito
- Refatorado `src/agent.py` com `argparse` para receber `--vaga`, `--perfil` (opcional) e `--smoke` (teste rápido de conectividade), consolidando um único bloco `if __name__ == "__main__":`.
- Modularizado o carregamento de arquivos com `load_prompt()` e `load_text_file()`, mantendo os prompts externos em `prompts/system.txt` e `prompts/human.txt`.
- Parametrizado o modelo da Groq via variável de ambiente `GROQ_MODEL` (padrão `openai/gpt-oss-120b`) com `build_llm()`.
- Ajustadas e endurecidas as regras de anti-alucinação em `prompts/system.txt` (proibição de inventar métricas, empresas ou ferramentas ausentes na entrada; marcação explícita de `[GAP - sem evidência no perfil]` quando não há perfil informado).
- Executada bateria de testes com **3 descrições reais de vagas** de domínios distintos para validar aderência, estrutura e generalização:
  - `samples/vaga_1.txt` — QA Tester / Automação (Doutor-IE) *(testada antes e depois do endurecimento do prompt)*.
  - `samples/vaga_2.txt` — Operações Financeiras / Antecipação de Recebíveis.
  - `samples/vaga_3.txt` — Consultor de Vendas / Representante Comercial (Litoral de SC).
- Auditadas as três saídas quanto ao formato (5–7 bullets, exatamente 8 perguntas de entrevista, checklist em 3 seções) e ausência de alucinações.

### Problemas encontrados e como resolveu
1. **`NameError: name 'analyze_job' is not defined` e `NameError: name 'load_prompt' is not defined`**
   - **Causa:** bloco `if __name__ == "__main__":` adicionado antes da definição/reorganização das funções correspondentes em `src/agent.py`.
   - **Solução:** reorganizado o arquivo de cima para baixo (`PROMPTS_DIR` -> `load_prompt` / `load_text_file` -> `build_llm` -> `analyze_job` -> `run_agent` -> `if __name__ == "__main__":`) e removido o segundo `if __name__ == "__main__":` duplicado.
2. **`groq.NotFoundError: 404 model_not_found` para `llama-3.3-70b-versatile`**
   - **Causa:** `analyze_job` ainda estava com o modelo hardcoded em `llama-3.3-70b-versatile`, indisponível na conta.
   - **Solução:** centralizada a criação do LLM em `build_llm()` lendo `GROQ_MODEL` do ambiente com fallback para `openai/gpt-oss-120b`.
3. **Alucinação parcial de métricas e ferramentas na 1ª execução de `vaga_1.txt`**
   - **Causa:** sem regras explícitas no `prompts/system.txt`, o modelo inventou ferramentas (Selenium, Java, Jenkins, TestRail, Zephyr, JIRA) e métricas (`30%`, `95%`, `48h`) ausentes no anúncio.
   - **Solução:** endurecido o `prompts/system.txt` com anti-alucinação estrita e marcação obrigatória `[GAP - sem evidência no perfil]`. No reteste de `vaga_1.txt` (e depois em `vaga_2.txt` e `vaga_3.txt`), as métricas/conquistas inventadas desapareceram.
4. **Pequena inconsistência no formato do checklist entre execuções**
   - **Observação:** na auditoria, o checklist variou entre lista com `markdown` / `[ ]` (`vaga_1`), tabela Markdown (`vaga_2`) e seções com `✔/✖` (`vaga_3`).
   - **Próximo passo:** padronizar o formato exato de saída do checklist no `prompts/system.txt` no dia 30/12.

### Aprendizados / Observações
- Testar o agente com vagas fora da área de TI (Finanças e Vendas) validou bem que não há vazamento de domínio/vício no prompt.
- Parametrizar o modelo via variável de ambiente (`GROQ_MODEL`) evita precisar editar código sempre que o catálogo do provedor mudar.
- Próximo passo (**30/12/2026**): padronizar o formato do checklist no prompt, adicionar tratamento de erros (chave inválida, resposta vazia, arquivo inexistente) e salvar a saída em arquivo Markdown.