# Guia Rápido: Skills e Rules (Cursor, Claude Code e VS Code)

Aprenda em 2 minutos a criar **Rules** (regras fixas) e **Skills** (fluxos automáticos de 1 comando) para a IA trabalhar do seu jeito.

---

## 1. Diferença em 10 segundos

- **Rule (Regra fixa):** diz *como sempre trabalhar* (estilo de código, nunca commitar na `main`). Carrega sempre ou por tipo de arquivo (`*.py`).
- **Skill (`SKILL.md`):** diz *qual fluxo executar agora* (passo a passo completo, ex.: SDLC do zero ao PR). Só carrega quando você chama (`/nome`) ou pede a tarefa.

> O formato `SKILL.md` segue o padrão aberto **Agent Skills** (`agentskills.io`): você escreve uma vez e usa nas 3 ferramentas.

---

## 2. Mapa Rápido: Onde Criar Cada Arquivo

| Ferramenta | Rule Global (sempre ativa) | Rule por Arquivo (glob) | Skill (`SKILL.md`) | Como chamar |
| :--- | :--- | :--- | :--- | :--- |
| **Cursor** | `.cursor/rules/geral.mdc` (`alwaysApply: true`) ou `AGENTS.md` | `.cursor/rules/<nome>.mdc` (`globs: "..."`) | `.cursor/skills/<nome>/SKILL.md` (ou `.agents/skills/<nome>/SKILL.md`) | `/nome` ou pedir no chat Agent |
| **Claude Code** | `CLAUDE.md` (raiz) | `.claude/rules/<nome>.md` (`paths: [...]`) | `.claude/skills/<nome>/SKILL.md` (ou `.agents/skills/<nome>/SKILL.md`) | `/nome` ou pedir no chat |
| **VS Code (Copilot)** | `.github/copilot-instructions.md` (ou `AGENTS.md`) | `.github/instructions/<nome>.instructions.md` (`applyTo: "..."`) | `.github/skills/<nome>/SKILL.md` (ou `.agents/skills/<nome>/SKILL.md`) | `/nome` ou pedir no chat Agent |

> **Dica:** para compartilhar a mesma skill entre as 3 ferramentas, use `.agents/skills/<nome>/SKILL.md` (ou copie para a pasta nativa da ferramenta que seu time usa).

---

## 3. Como Criar uma Rule (Copiar e Colar)

### Cursor — `.cursor/rules/python.mdc`
```markdown
---
description: Padrões obrigatórios para arquivos Python
globs: "**/*.py"
alwaysApply: false
---
- Nunca commitar ou fazer push direto na `main`.
- Usar type hints em funções novas e validar entradas com `ValueError`.
- Sempre rodar `ruff check .` e `pytest -v` antes de finalizar.
```
> Para rule global no Cursor: use `alwaysApply: true` e remova a linha `globs`.

### Claude Code — `.claude/rules/python.md` (ou `CLAUDE.md` na raiz)
```markdown
---
paths:
  - "**/*.py"
---
- Nunca commitar ou fazer push direto na `main`.
- Usar type hints em funções novas e validar entradas com `ValueError`.
- Sempre rodar `ruff check .` e `pytest -v` antes de finalizar.
```
> **Atenção:** no YAML de `paths:`, coloque sempre o glob entre aspas (`"**/*.py"`). Para regras globais, coloque direto no `CLAUDE.md`.

### VS Code (Copilot) — `.github/instructions/python.instructions.md`
```markdown
---
applyTo: "**/*.py"
---
- Nunca commitar ou fazer push direto na `main`.
- Usar type hints em funções novas e validar entradas com `ValueError`.
- Sempre rodar `ruff check .` e `pytest -v` antes de finalizar.
```
> **Atenção:** sem `applyTo:`, o arquivo `.instructions.md` não ativa automaticamente. Para regras globais, use `.github/copilot-instructions.md`.

---

## 4. Como Criar uma Skill que Faz Tudo em 1 Comando (Exemplo: SDLC Completo)

### Estrutura de pasta
```text
.agents/skills/sdlc-fluxo/   # (ou .cursor/skills/, .claude/skills/, .github/skills/)
└── SKILL.md                 # Nome da pasta = campo name no frontmatter
```

### Mapa Visual da Skill (SDLC + TDD + Loops)
```mermaid
flowchart TD
    START(["Chamar /sdlc-fluxo + Card"]) --> CARD["1. Analisar Card (Objetivo, critérios de aceite, regras de negócio)"]
    CARD --> TRIAGE["2. Triagem (Tipo feat/fix/refactor/docs, escopo, risco, dependências)"]
    TRIAGE --> UNDERSTAND["3. Entender o que fazer (Ler código, testes, AGENTS.md e docs oficiais)"]
    UNDERSTAND --> SURE{"4. 100% de certeza do que fazer?"}

    SURE -->|"Não (Ambíguo / Falta info)"| CLARIFY["Parar e alinhar com o usuário antes de codar"]
    CLARIFY --> UNDERSTAND

    SURE -->|"Sim"| BRANCH["5. Branch isolada (Conventional branch, nunca na main)"]
    BRANCH --> TDD_RED["6. TDD - RED (Escrever teste do requisito/bug e confirmar falha)"]
    TDD_RED --> TDD_GREEN["7. TDD - GREEN (Código mínimo, tipado e seguro para passar)"]
    TDD_GREEN --> TDD_REFACTOR["8. TDD - REFACTOR (Clean Code, SOLID, sem duplicação)"]
    TDD_REFACTOR --> GATES["9. Quality & Security Gates (Suíte completa + Lint + Typecheck + OWASP/Segredos)"]

    GATES --> RESULT{"Tudo verde e sem quebrar nada?"}
    RESULT -->|"Falhou (Erro resolvível)"| DIAG["Analisar erro real / stack trace"]
    DIAG --> TDD_GREEN

    RESULT -->|"Blocker encontrado"| BLOCKER["Loop de Blocker: Analisar causa raiz e reanalisar abordagem"]
    BLOCKER --> SOLVABLE{"Destrava de forma limpa (sem gambiarra)?"}
    SOLVABLE -->|"Sim (Novo plano)"| UNDERSTAND
    SOLVABLE -->|"Não (Permissão, API, decisão)"| STOP["Parar e reportar blocker + diagnóstico ao usuário"]

    RESULT -->|"Sim (100% verde)"| DOCS["10. Docs & Auto-review (Atualizar docs/contratos + revisar git diff)"]
    DOCS --> SHIP["11. Conventional Commit + Push + PR pequeno com evidências reais"]
    SHIP --> MERGE{"Usuário pediu merge?"}
    MERGE -->|"Sim + CI verde"| DONE(["Merge + Sincronizar main"])
    MERGE -->|"Não"| WAIT(["Aguardar Code Review no PR"])
```

### Mapa Mental em Árvore (Visão Rápida)
```text
SKILL /sdlc-fluxo (SDLC + TDD + PADRÕES ATUAIS)
│
├── 1. ANALISAR O CARD
│   ├── Ler descrição, critérios de aceite, comentários e anexos
│   └── Separar o que está no escopo do que não está
│
├── 2. TRIAGEM
│   ├── Classificar: feat / fix / refactor / test / docs
│   ├── Mapear arquivos impactados e dependências (sem inventar lib)
│   └── Avaliar risco de regressão e impacto em contratos/APIs
│
├── 3. ENTENDER + PORTÃO DE CERTEZA
│   ├── Ler AGENTS.md / CLAUDE.md / Rules e código + testes atuais
│   ├── Consultar doc oficial (ex.: Context7 MCP) em caso de dúvida de API
│   └── Tem 100% de certeza? Não → PARAR e perguntar antes de codar
│
├── 4. ENGINEERING LOOP COM TDD (RED → GREEN → REFACTOR)
│   ├── Criar branch isolada (nunca na main)
│   ├── RED: escrever teste primeiro (feliz + borda/erro) e vê-lo FALHAR
│   ├── GREEN: implementar o mínimo limpo para o teste PASSAR
│   ├── REFACTOR: limpar código mantendo os testes verdes
│   └── Falhou? Ler erro real → corrigir causa raiz → repetir loop
│
├── 5. PADRÕES EXIGIDOS ATUALMENTE (TRAVA CONTÍNUA)
│   ├── Clean Code & SOLID: funções curtas, responsabilidade única, sem over-engineering
│   ├── Tipagem & Validação: type hints / strict mode + validar entradas nas bordas
│   ├── Segurança (OWASP / Shift-Left): zero segredos/tokens/PII, validar inputs, menor privilégio
│   ├── Observabilidade: logs claros nos pontos críticos (sem vazar dados sensíveis)
│   ├── Não Quebrar Nada: suíte COMPLETA de testes + lint + typecheck + build verdes
│   ├── Higiene de IA: nunca apagar/enfraquecer teste para passar; só afirmar o que rodou
│   └── Documentação viva: atualizar README/docs/schemas se o comportamento mudou
│
├── 6. LOOP DE BLOCKER (ANALISAR E REANALISAR)
│   ├── Identificar causa raiz (conflito, dependência, ambiente, regra indefinida)
│   ├── Reanalisar caminho limpo → se existir, voltar ao passo 3
│   └── Se for bloqueio externo → PARAR e reportar diagnóstico claro (zero gambiarra)
│
└── 7. ENTREGA PROFISSIONAL (GIT & PR)
    ├── Auto-review: git status + git diff mínimo e focado (1 card = 1 PR)
    ├── Conventional Commits (feat:, fix:, refactor:, test:, docs:)
    ├── Push + PR com resumo, riscos e saída real dos testes/lint
    └── Merge só com CI verde e quando pedido explicitamente
```

### Template pronto (`SKILL.md`)
````markdown
---
name: sdlc-fluxo
description: Executa o fluxo SDLC completo com triagem, TDD (Red-Green-Refactor), loops de engenharia e blocker, quality/security gates e abertura de PR sem quebrar nada. Use quando o usuário pedir para entregar uma feature, correção ou documentação de ponta a ponta.
---

# Fluxo SDLC Automático (TDD + Padrões Atuais)

## Travas de Segurança e Higiene de IA
- Nunca commitar ou fazer push direto na `main`.
- Nunca incluir senhas, tokens, chaves de API ou dados pessoais reais (PII).
- Nunca apagar, pular ou enfraquecer testes para "ficar verde".
- Só afirmar resultados de comandos realmente executados.
- Zero gambiarra: se houver blocker externo ou dúvida de requisito, parar e alinhar.

## Padrões Obrigatórios
- **TDD:** escrever teste primeiro (RED), implementar mínimo limpo (GREEN), refatorar mantendo verde (REFACTOR).
- **Clean Code & SOLID:** funções curtas, responsabilidade única, sem over-engineering.
- **Tipagem & Validação:** type hints / strict mode e validação de entradas nas bordas.
- **Segurança (OWASP / Shift-Left):** validar inputs, menor privilégio, checar dependências antes de instalar.
- **Observabilidade & Docs:** logs claros sem vazar dados sensíveis; atualizar README/docs/schemas se o comportamento mudar.

## Fluxo (executar em ordem, sem pular)
1. **Analisar o card:** ler descrição, critérios de aceite, comentários e separar o que está fora de escopo.
2. **Triagem:** classificar (`feat`/`fix`/`refactor`/`test`/`docs`), mapear arquivos/dependências impactados e riscos de regressão.
3. **Entender e Portão de Certeza:** ler `AGENTS.md`/`CLAUDE.md`, código e testes atuais (e docs oficiais se houver dúvida de API). Se não houver 100% de certeza, **parar e perguntar antes de codar**.
4. **Branch isolada:** atualizar `main` (`git switch main` + `git pull`) e criar branch `<tipo>/<slug>`.
5. **Engineering Loop com TDD:**
   - **RED:** criar/ajustar testes (caminho feliz + borda/erro) e confirmar que falham.
   - **GREEN:** escrever o código mínimo, tipado e seguro para passar.
   - **REFACTOR:** melhorar clareza/estrutura mantendo testes verdes.
6. **Trava "Não Quebrar Nada" (Quality & Security Gates):** rodar suíte completa de testes, lint (ex.: `ruff check .`), typecheck/build se houver. Se falhar por erro resolvível, analisar o erro real e voltar ao passo 5.
7. **Loop de Blocker:** se travar (conflito, dependência, bug antigo, falta de acesso), analisar causa raiz e reanalisar caminho limpo voltando ao passo 3; se for bloqueio externo, **parar e reportar diagnóstico objetivo**.
8. **Docs & Auto-revisão:** atualizar documentação/contratos impactados e revisar `git status` + `git diff` (mudança mínima, zero sobra/segredo).
9. **Entrega:** Conventional Commit (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`), `git push -u origin <branch>` e `gh pr create` com resumo, riscos e saída real dos testes/lint.
10. **Merge (opcional):** rodar `gh pr merge` **somente se o usuário pediu explicitamente** e com CI verde.

## Saída Final Obrigatória
- Branch criada e hash do commit
- Evidência real dos testes (RED/GREEN + suíte completa) e lint/typecheck
- Link do PR criado (e status do merge ou blockers, se houver)
````

### Como chamar no chat
- **Comando direto:** `/sdlc-fluxo adicionar filtro --done no QuestLog`
- **Texto natural:** `Use a skill sdlc-fluxo para adicionar filtro --done no QuestLog`

---

## 5. Anatomia de Qualquer Skill "Chama e Faz Tudo"

Para automatizar qualquer outro fluxo (deploy, code review, correção de bug), repita estes **4 blocos**:
1. **`name` + `description`:** diga *o que faz* e *quando usar* (`Use quando...`).
2. **Travas de segurança:** o que nunca fazer e quando parar.
3. **Passos numerados:** etapas em ordem com comandos verificáveis (ex.: testes, lint, `gh pr create`).
4. **Saída final obrigatória:** o que a IA deve provar ao terminar (hash, testes, link).

---

## 6. Checklist de 30 Segundos (Antes de Usar)

- [ ] A pasta da skill está no caminho certo (`.cursor/skills/`, `.claude/skills/`, `.github/skills/` ou `.agents/skills/`).
- [ ] O arquivo dentro da pasta se chama exatamente `SKILL.md`.
- [ ] O campo `name` no YAML é igual ao nome da pasta (só letras minúsculas, números e `-`).
- [ ] Em Rules por arquivo, o glob (`globs`, `paths` ou `applyTo`) está entre aspas.
- [ ] Testou no chat chamando `/nome-da-skill` para confirmar que a IA seguiu os passos na ordem.
