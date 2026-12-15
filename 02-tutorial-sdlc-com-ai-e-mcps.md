# Trilha 2: Tutorial de SDLC com AI Assistant + MCPs

Se na Trilha 1 você fez cada etapa no braço para entender os fundamentos, agora vai aprender como programadores modernos usam um **AI Assistant** (como Claude Code, Cursor, Antigravity, VS Code Copilot ou Cline) conectado a ferramentas externas via **MCP (Model Context Protocol)** para acelerar todas as fases do SDLC sem perder o controle da qualidade.

---

## 1. O que é um AI Assistant de Programação? (Piloto e Copiloto)

Pense em um avião com **piloto** e **copiloto**:
- **Você é o Piloto:** decide para onde o projeto vai, escolhe as regras, confere os instrumentos e aprova a aterrissagem (o código final).
- **A IA é o Copiloto:** escreve rascunhos rapidamente, sugere testes, consulta documentação, lê logs de erro e ajuda a encontrar bugs.

Se o piloto dormir e deixar o copiloto voar sem conferir nada, o avião pode bater. Por isso a regra número 1 desta trilha é: **a IA acelera, mas você revisa e testa!**

---

## 2. O que é MCP (Model Context Protocol)?

Sem MCP, uma IA é como um gênio trancado em uma sala sem internet e sem acesso aos seus aplicativos: você precisa ficar copiando e colando texto da sua tela para o chat o tempo todo.

O **MCP (*Model Context Protocol*)**, criado originalmente pela Anthropic e hoje mantido sob a Agentic AI Foundation (Linux Foundation), é um padrão aberto que funciona como o **"cabo USB-C da inteligência artificial"**. Com ele, qualquer AI Assistant compatível consegue se conectar de forma padronizada e segura às suas ferramentas (GitHub, documentação, navegador, banco de dados, monitoramento de erros etc.).

### Como o MCP funciona por dentro (sem complicação)
1. **MCP Host:** é o aplicativo onde você conversa com a IA (ex.: seu editor de código ou cliente de IA).
2. **MCP Client:** é a "tomada" interna criada pelo Host para falar com um servidor específico.
3. **MCP Server:** é o programinha conector que dá superpoderes à IA para uma ferramenta específica (por exemplo, o servidor do GitHub ou o do Playwright).

Cada MCP Server oferece até **3 tipos de peças** para a IA:
- **Resources (Recursos):** informações que a IA pode **ler** (ex.: conteúdo de um arquivo ou esquema de banco).
- **Tools (Ferramentas):** ações que a IA pode **executar** (ex.: criar uma Issue, rodar uma query SQL, clicar em um botão no navegador).
- **Prompts:** modelos prontos de instruções guiadas.

E como eles conversam? Via mensagens estruturadas (JSON-RPC 2.0) usando dois caminhos principais:
- **Stdio (Local):** o servidor roda direto no seu computador como um processo filho (ótimo para ferramentas locais).
- **Streamable HTTP (Remoto):** o servidor roda na nuvem e responde pela internet (ótimo para serviços como GitHub remoto).

```mermaid
flowchart LR
    U["Você (Piloto)"] --> HOST["AI Assistant (MCP Host)"]
    HOST --> GH["GitHub MCP Server (Issues, PRs, Actions)"]
    HOST --> C7["Context7 MCP (Docs atualizadas)"]
    HOST --> PW["Playwright MCP (Navegador real)"]
    HOST --> SQ["SQLite MCP (Banco de dados)"]
    HOST --> SN["Sentry MCP (Erros de produção)"]
    HOST --> NT["Linear / Notion MCP (Tarefas e Specs)"]
```

---

## 3. Mapa Completo: Quais MCPs Usar em Cada Fase do SDLC?

> **Importante:** a maioria dos assistentes modernos de código (em editores ou terminais) **já tem ferramentas nativas** para editar arquivos do projeto e rodar comandos no seu terminal (como `pytest` e `ruff`). Você adiciona **MCPs** principalmente para conectar a IA a **serviços externos** ou **capacidades especializadas**!

Veja exatamente quais MCPs ajudam em cada fase do ciclo:

| Fase do SDLC | O que fazer nesta fase | MCP(s) Recomendado(s) | Para que serve na prática |
| :--- | :--- | :--- | :--- |
| **1. Planejamento** | Transformar ideia em tarefas, User Stories e Issues | **GitHub MCP Server**, **Linear MCP**, **Notion MCP** | Ler notas de produto no Notion, criar Issues no GitHub ou tickets no Linear sem sair do chat. |
| **2. Design & Docs** | Consultar bibliotecas atualizadas e desenhar arquitetura | **Context7 MCP**, **Notion MCP** | O **Context7** busca a documentação oficial da versão exata de bibliotecas (libs como `pytest`, `FastAPI`, `Pydantic`) para a IA não inventar código antigo. |
| **3. Git & Setup** | Conferir histórico, branches e diffs com segurança | **Git MCP Server** (referência oficial `modelcontextprotocol/servers`), **GitHub MCP Server** | Inspecionar `git status`, histórico de commits e branches remotas antes de mexer no código. |
| **4. Desenvolvimento** | Escrever código Python e evoluir para banco de dados | **Filesystem MCP** (se o Host não tiver acesso nativo ao disco), **Context7 MCP**, **SQLite MCP** | O **SQLite MCP** deixa a IA inspecionar tabelas e testar consultas SQL quando o app cresce além de um simples JSON. |
| **5. Testes & QA** | Garantir que tudo funciona sem quebrar nada | *(Terminal nativo com `pytest`/`ruff`)* + **Playwright MCP** (`microsoft/playwright-mcp`) | Quando seu projeto virar site/API web, o **Playwright MCP** abre um navegador real, lê a estrutura da página (accessibility snapshot) e testa cliques e formulários. |
| **6. Code Review & PR** | Abrir Pull Request, revisar mudanças e responder comentários | **GitHub MCP Server** (`github/github-mcp-server`) | Cria o PR com resumo completo, lê comentários de revisão e confere quais arquivos mudaram. |
| **7. CI/CD & Deploy** | Acompanhar robôs de teste (GitHub Actions) e lançar versões | **GitHub MCP Server** | Verifica por que um workflow do GitHub Actions falhou, lê os logs do erro e ajuda a publicar Releases. |
| **8. Monitoramento** | Descobrir erros reais depois do lançamento | **Sentry MCP**, **GitHub MCP Server** | O **Sentry MCP** puxa os erros e *stack traces* reais que aconteceram com usuários para a IA investigar a causa raiz. |
| **9. Manutenção** | Priorizar bugs e lançar correções (`fix/`) | **GitHub MCP Server**, **Linear MCP**, **Sentry MCP** | Conecta o erro do Sentry direto a uma nova Issue e ao PR de correção. |

### Kit Inicial Recomendado (Comece com apenas 2!)
Não tente instalar 10 MCPs no primeiro dia — isso só confunde. Para projetos em Python no GitHub, comece com estes **2 MCPs essenciais**:
1. **GitHub MCP Server (oficial):** conecta seu assistente às suas Issues, Pull Requests e GitHub Actions.
   - Pode ser usado via **servidor remoto oficial** (`https://api.githubcopilot.com/mcp/`, autenticado por OAuth ou token) ou **container Docker local** (`ghcr.io/github/github-mcp-server`).
2. **Context7 MCP:** garante que a IA sempre consulte a documentação mais recente de Python e bibliotecas antes de escrever código.

Exemplo ilustrativo de como clientes MCP configuram o GitHub MCP — a chave principal do JSON muda conforme o MCP Host (por exemplo, o VS Code usa `"servers"`, enquanto Claude Desktop e Cursor costumam usar `"mcpServers"`). Nunca coloque tokens reais em arquivos versionados: use variáveis de ambiente ou placeholders como `<SEU_TOKEN_AQUI>`.

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Ou rodando localmente via Docker (quando preferir execução local com token de escopo mínimo):

```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<SEU_TOKEN_AQUI>"
      }
    }
  }
}
```

---

## 4. Preparando o Projeto para a IA (`AGENTS.md`)

Antes de pedir código para o AI Assistant, existe um truque profissional super simples: criar um arquivo chamado **`AGENTS.md`** na raiz do projeto (como fizemos em [`projeto-questlog/AGENTS.md`](./projeto-questlog/AGENTS.md)).

Ele funciona como o **manual de regras da casa** para a IA. Toda vez que a IA abrir o projeto, ela lê essas regras:

```markdown
## Regras Obrigatórias para a IA
1. Nunca commitar ou fazer push direto na branch `main`.
2. Sempre mantenha a lógica separada da interface: não coloque `print()` dentro de `core.py`.
3. Use type hints e valide entradas levantando `ValueError` em português.
4. Toda nova função precisa de testes em `tests/` cobrindo caminho feliz e erros.
5. Rode `ruff check .` e `pytest -v` após editar código.
6. Nunca inclua senhas, tokens ou dados pessoais reais no código ou nos testes.
```

---

## 5. Passo a Passo Prático: Nova Feature com IA + MCPs!

Vamos imaginar que o **QuestLog v1.0.0** já está pronto (da Trilha 1) e agora você quer criar a versão **v1.1.0** com uma novidade:
> **Nova Feature:** Sistema de **Conquistas (Badges)**! Por exemplo: completar a primeira missão dá a conquista *"Primeiro Passo"*; chegar ao Nível 2 dá a conquista *"Aprendiz Dedicado"*.

Veja como conduzir cada fase do SDLC usando a fórmula de ouro dos prompts:
**Contexto + Tarefa + Regras + Critério de Pronto**.

### Passo 1 — Planejamento (GitHub MCP / Notion MCP)
- **MCP usado:** `GitHub MCP Server` (ou `Linear` / `Notion`).
- **Prompt para o Assistente:**
  > *"Leia o arquivo `AGENTS.md` e o `src/questlog/core.py`. Quero adicionar um sistema de conquistas (badges) no QuestLog. Crie uma Issue no GitHub pelo GitHub MCP com: 1) objetivo da feature, 2) 3 critérios de aceitação claros (ex.: badge 'Primeiro Passo' ao concluir 1 missão; badge 'Aprendiz Dedicado' ao atingir 100 XP / Nível 2) e 3) checklist de tarefas técnicas."*
- **Check do Piloto:** leia a Issue gerada antes de continuar. As regras das conquistas fazem sentido e são simples de testar?

### Passo 2 — Design & Documentação (Context7 MCP)
- **MCP usado:** `Context7 MCP`.
- **Prompt para o Assistente:**
  > *"Antes de escrever código, desenhe como ficaria a função pura `calcular_conquistas(missoes)` em `core.py` e o novo comando `questlog badges` em `cli.py`, sem quebrar o formato atual de `quests.json`. Se precisar usar recursos novos do `pytest` ou `argparse`, consulte a documentação atualizada via Context7 MCP antes de propor o código."*
- **Check do Piloto:** confira se a IA respeitou a separação de responsabilidades (nada de `print()` dentro de `core.py`!).

### Passo 3 — Git & Setup da Branch (Git MCP / Terminal)
- **Ferramenta:** `Git MCP Server` ou terminal da IA.
- **Prompt para o Assistente:**
  > *"Confira com `git status` se a branch `main` está limpa e atualizada. Crie e mude para a branch `feat/conquistas`."*
- **Check do Piloto:** confirme que você **não** está na `main`!

### Passo 4 — Desenvolvimento Guiado (AI + `AGENTS.md`)
- **Ferramenta:** edição de arquivos do Assistente (+ `SQLite MCP` se no futuro você trocar `quests.json` por banco SQLite).
- **Prompt para o Assistente:**
  > *"Seguindo as regras do `AGENTS.md` e os critérios da Issue que criamos, implemente `calcular_conquistas` em `src/questlog/core.py` e o subcomando `badges` em `src/questlog/cli.py`. Não altere funções existentes sem necessidade e adicione docstrings e type hints."*
- **Check do Piloto:** abra o diff dos arquivos alterados. Você entende cada linha que a IA escreveu? Se não entender alguma parte, peça: *"Explique essa função como se eu tivesse 14 anos"*.

### Passo 5 — Testes & QA (Pytest, Ruff e Playwright MCP)
- **Ferramenta:** terminal nativo (`pytest`, `ruff`) + **`Playwright MCP`** (caso o projeto tenha interface web no futuro).
- **Prompt para o Assistente:**
  > *"Crie testes em `tests/test_conquistas.py` cobrindo: jogador sem missões (0 conquistas), 1 missão concluída ('Primeiro Passo') e 100+ XP ('Aprendiz Dedicado'). Em seguida, rode `ruff check .` e `pytest -v` e me mostre a saída real dos comandos."*
- **Dica para projetos Web:** se amanhã você criar um site com Flask/FastAPI para o QuestLog, pode pedir ao assistente: *"Use o Playwright MCP para abrir `http://localhost:8000`, adicionar uma missão na tela e verificar se a conquista apareceu sem erros no console."*
- **Check do Piloto:** **nunca** aceite apenas *"pronto, deve funcionar"*. Exija ver a saída real do `pytest` e do `ruff` passando!

### Passo 6 — Code Review & Pull Request (GitHub MCP)
- **MCP usado:** `GitHub MCP Server`.
- **Prompt para o Assistente:**
  > *"Rode `git diff` para revisar se não há segredos, prints esquecidos ou arquivos temporários. Faça commit na branch `feat/conquistas` com mensagem no padrão Conventional Commits, dê push para `origin` e abra um Pull Request no GitHub pelo GitHub MCP ligando à Issue da feature."*
- **Check do Piloto:** leia o PR no GitHub como se fosse outra pessoa avaliando seu trabalho antes de clicar em **Merge**.

### Passo 7 — CI/CD & Diagnóstico de Falha (GitHub MCP)
- **MCP usado:** `GitHub MCP Server`.
- Imagine que o robô do GitHub Actions ficou vermelho! Em vez de ficar procurando o erro em 500 linhas de log:
- **Prompt para o Assistente:**
  > *"Use o GitHub MCP para checar o status do workflow de CI no nosso último PR. Se algum passo falhou, leia os logs do job, me explique a causa em linguagem simples e sugira a correção."*
- **Check do Piloto:** confira se a correção resolveu a causa real (e não "apagou o teste" só para ficar verde!).

### Passo 8 — Release `v1.1.0` (GitHub MCP + Terminal)
- **MCP usado:** `GitHub MCP Server`.
- **Prompt para o Assistente:**
  > *"Após o merge na `main`, atualize a versão para `1.1.0` em `pyproject.toml` e `src/questlog/__init__.py`, crie a tag anotada `v1.1.0` e gere um rascunho de Release Notes no GitHub explicando as novidades para usuários."*
- **Check do Piloto:** confira se `pyproject.toml` e `__init__.py` mostram a mesma versão (`1.1.0`), se todos os testes continuam passando na `main` e se o texto das Release Notes não expõe informações internas.

### Passo 9 — Monitoramento & Caça a Bugs (Sentry MCP + GitHub MCP)
- **MCP usado:** `Sentry MCP` + `GitHub MCP Server`.
- Quando um app está online com usuários reais, erros inesperados vão para ferramentas como o Sentry.
- **Prompt para o Assistente:**
  > *"Consulte os erros mais recentes no Sentry MCP, identifique o arquivo e a linha do stack trace, crie um teste no `pytest` que reproduza exatamente esse bug e abra uma branch `fix/...` com a correção."*
- **Check do Piloto:** confirme que o novo teste falhava antes da correção (provando que reproduz o bug) e passou depois, sem quebrar nenhum teste antigo.

---

## 6. Os 6 Mandamentos de Segurança com IA e MCPs

1. **Nunca passe segredos para a IA ou no código:** nada de senhas, chaves de API, tokens do GitHub ou dados pessoais reais (CPF, e-mail pessoal de terceiros, endereço). Use variáveis de ambiente (`.env` listado no `.gitignore`).
2. **Menor privilégio nos MCPs:** se um MCP só precisa ler um banco ou repositório para consultar algo, dê permissão apenas de leitura. E nunca autorize ações destrutivas (apagar repositório, deletar banco) sem revisar antes.
3. **Revise sempre o `git diff`:** a IA pode apagar algo importante sem querer ou adicionar uma biblioteca que você não pediu.
4. **Rode os testes de verdade:** IA erra contas e inventa funções que não existem (*alucinação*). O `pytest` e o `ruff` são o seu detector de mentiras.
5. **Desconfie de bibliotecas desconhecidas:** antes de rodar `pip install` em um pacote sugerido pela IA, confira se ele realmente existe e é oficial (usando o **Context7 MCP** ou o site oficial [pypi.org](https://pypi.org/)).
6. **Use a IA para aprender, não para copiar no escuro:** se não entendeu o código gerado, peça para a IA explicar passo a passo antes de aceitar!

---

## 7. Comparação Direta: Modo Normal vs. Modo com AI + MCPs

| Fase do SDLC | Modo Normal (Trilha 1) | Modo com AI + MCPs (Trilha 2) | O que NUNCA muda (sua responsabilidade) |
| :--- | :--- | :--- | :--- |
| **Planejamento** | Escreve User Stories e Issues manualmente no GitHub | IA ajuda a quebrar a ideia e cria Issues via **GitHub/Linear MCP** | Decidir o que o projeto precisa fazer |
| **Design** | Pesquisa docs no navegador e desenha estrutura na mão | **Context7 MCP** traz docs atualizadas e IA sugere arquitetura | Garantir código simples e organizado |
| **Desenvolvimento** | Digita todo o código e consulta exemplos na mão | IA escreve rascunhos seguindo `AGENTS.md` + **SQLite MCP** se houver DB | Entender cada arquivo e revisar o `git diff` |
| **Testes & QA** | Escreve todos os testes manualmente e roda `pytest` | IA gera casos de borda no `pytest` + **Playwright MCP** em apps web | Rodar os testes e conferir se testam o comportamento certo |
| **PR & CI/CD** | Escreve PR, lê logs de erro do Actions na mão | **GitHub MCP** abre PR e resume logs de falha do Actions | Fazer o Code Review final antes do Merge |
| **Manutenção** | Lê logs manuais e investiga bug linha por linha | **Sentry MCP** puxa o erro real e IA sugere teste de regressão | Aprovar a correção e a nova versão |

---

**Quer consultar comandos rápidos ou revisar alguma palavra técnica?** Vá para o **[Glossário e Cola Rápida de Comandos](./03-glossario-e-cola-de-comandos.md)**!
