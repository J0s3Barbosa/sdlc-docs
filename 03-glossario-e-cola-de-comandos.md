# Glossário e Cola Rápida de Comandos

Esqueceu o que significa uma palavra em inglês ou qual comando usar no terminal? Este arquivo é a sua "cola oficial" (pode consultar sem medo!).

---

## 1. Glossário Traduzido (Sem "Tecniquês" Difícil)

| Termo | O que significa de verdade |
| :--- | :--- |
| **SDLC** (*Software Development Life Cycle*) | O ciclo completo de etapas para criar, testar, lançar e manter um programa organizado. |
| **Backlog** | A lista de tarefas e ideias futuras de um projeto. |
| **Issue** | Um "cartão de tarefa" ou aviso de bug dentro do GitHub (ou Linear/Jira). |
| **Kanban** | Um quadro com colunas (ex.: *A Fazer*, *Fazendo*, *Feito*) para visualizar o andamento das tarefas. |
| **Repositório (Repo)** | A pasta do seu projeto guardada pelo Git, contendo todo o código e o histórico de versões. |
| **Commit** | Um *checkpoint* (save game) das suas alterações no código, com uma mensagem curta explicando o que mudou. |
| **Branch** | Uma linha do tempo separada ("universo paralelo") para desenvolver novidades sem estragar a `main`. |
| **`main`** | A branch principal do projeto. Regra de ouro: ela deve estar sempre funcionando! |
| **Merge** | Juntar o código de uma branch (ex.: `feat/xp`) de volta para dentro da `main`. |
| **Pull Request (PR)** | Um pedido oficial no GitHub para revisar e juntar sua branch na `main`. |
| **Conflito (*Merge Conflict*)** | Quando duas branches mexeram exatamente nas mesmas linhas de um arquivo e o Git pede para você escolher qual fica. |
| **`.gitignore`** | Arquivo que lista pastas e arquivos que o Git deve ignorar (como `.venv/` e senhas em `.env`). |
| **Ambiente Virtual (`venv`)** | Uma "mochila isolada" com o Python e as bibliotecas de um único projeto, para não misturar versões. |
| **Dependência** | Qualquer biblioteca externa que o seu projeto precisa para funcionar ou testar (ex.: `pytest`, `ruff`). |
| **Linter / Formatter (`ruff`)** | Ferramenta que verifica erros bobos, estilo PEP 8 e organiza espaços/imports do seu código Python. |
| **Teste Unitário (`pytest`)** | Um pequeno programa que testa uma função específica para garantir que ela responde certo (até para entradas erradas). |
| **CI/CD** | **CI** = robô que testa seu código automaticamente a cada `push`/PR. **CD** = robô que publica/entrega a versão nova após os testes passarem. |
| **Deploy** | Colocar seu programa/site funcionando em um servidor ou empacotar para outras pessoas usarem. |
| **SemVer (*Semantic Versioning*)** | Padrão de versão `MAJOR.MINOR.PATCH` (ex.: `1.0.0`): mudança grande, novidade compatível ou correção de bug. |
| **Log (`logging`)** | Mensagens registradas pelo sistema explicando o que aconteceu por baixo dos panos (`INFO`, `WARNING`, `ERROR`). |
| **AI Assistant** | Assistente de inteligência artificial integrado ao seu editor ou terminal para ajudar a programar. |
| **MCP (*Model Context Protocol*)** | Padrão aberto ("cabo USB-C da IA") que conecta seu assistente a ferramentas externas como GitHub, Docs, Playwright e bancos de dados. |
| **MCP Host / MCP Server** | **Host** é o app da IA que você usa; **Server** é o conector que dá acesso a uma ferramenta externa. |
| **Rule (Regra de IA)** | Arquivo de regras permanentes do projeto (ex.: `.cursor/rules/*.mdc`, `CLAUDE.md`, `.github/copilot-instructions.md`) que define padrões fixos para a IA. |
| **Skill (`SKILL.md`)** | Pacote reutilizável sob demanda (padrão aberto Agent Skills) que ensina à IA um fluxo completo de vários passos em um único comando (ex.: `/sdlc-fluxo`). |
| **Prompt** | O pedido ou instrução que você escreve para o AI Assistant. |
| **Alucinação (de IA)** | Quando a IA inventa uma função, biblioteca ou resposta errada com cara de verdade. Por isso rodamos sempre `pytest` e `ruff`! |

---

## 2. Cola Rápida: Git do Dia a Dia

```bash
# 1. Conferir em qual branch você está e o que mudou
git status

# 2. Ver as linhas exatas que você alterou
git diff

# 3. Atualizar sua branch main com o que está no GitHub
git switch main
git pull origin main

# 4. Criar uma branch nova para sua tarefa
git switch -c feat/nome-da-tarefa

# 5. Salvar alterações (criar um commit)
git add .
git commit -m "feat: descreve em poucas palavras o que voce fez"

# 6. Enviar sua branch para o GitHub
git push -u origin feat/nome-da-tarefa

# 7. Desfazer alteração não commitada em um arquivo específico
git restore caminho/do/arquivo.py

# 8. Apagar branch local antiga depois que o PR já foi mergeado
git branch -d feat/nome-da-tarefa
```

---

## 3. Cola Rápida: Python, `venv`, `ruff` e `pytest`

### Criar e ativar o ambiente virtual
- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- **Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### Instalar, verificar qualidade e testar
```bash
# Instalar projeto em modo editável + ferramentas de dev
pip install -e ".[dev]"

# Conferir estilo e possíveis bugs com Ruff
ruff check .

# Formatar código automaticamente com Ruff
ruff format .

# Rodar todos os testes com detalhes
pytest -v

# Rodar apenas um arquivo de teste específico
pytest tests/test_core.py -v
```

---

## 4. Cola de Prompts Reutilizáveis (Para Usar com IA + MCPs)

Copie, adapte os trechos entre `[colchetes]` e use com seu AI Assistant:

### Template 1 — Planejar uma Feature (com GitHub MCP)
```text
Leia o AGENTS.md e os arquivos em src/.
Quero implementar [descreva a ideia].
Antes de alterar qualquer arquivo, crie uma Issue no GitHub pelo GitHub MCP com:
- Objetivo claro em 2 linhas;
- 3 critérios de aceitação testáveis;
- Lista de arquivos que precisam mudar.
```

### Template 2 — Consultar Documentação Antes de Codar (com Context7 MCP)
```text
Preciso usar [nome da biblioteca, ex: FastAPI / pytest] para [objetivo].
Consulte a documentação atualizada via Context7 MCP para a versão atual e me mostre um exemplo mínimo e limpo antes de editar o projeto.
```

### Template 3 — Implementar + Testar com Qualidade
```text
Na branch atual (não na main!), implemente [funcionalidade] seguindo as regras do AGENTS.md.
Escreva testes unitários em tests/ cobrindo o caminho feliz e pelo menos 2 casos de erro.
Ao terminar, rode `ruff check .` e `pytest -v` e me mostre a saída real.
```

### Template 4 — Investigar Bug (com Sentry MCP / Logs)
```text
Analise este erro [cole o erro ou peça para buscar no Sentry MCP].
1. Explique a causa raiz em linguagem simples.
2. Crie primeiro um teste no pytest que reproduza o bug (falhando).
3. Corrija o código e prove que o teste e o `ruff check .` passam.
```

### Template 5 — Pedir Explicação (Modo Aprendizado)
```text
Explique passo a passo o que a função [nome_da_funcao] faz, como se eu tivesse 14 anos e estivesse aprendendo Python agora. Diga também o que aconteceria se eu passasse um valor inválido para ela.
```
