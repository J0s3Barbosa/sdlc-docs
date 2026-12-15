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

### Fluxo que a Skill automatiza
```mermaid
flowchart LR
    A["Chamar /sdlc-fluxo"] --> B["1. Branch"]
    B --> C["2. Código + Testes"]
    C --> D["3. Lint + Diff"]
    D --> E["4. Commit + Push"]
    E --> F["5. PR"]
```

### Template pronto (`SKILL.md`)
````markdown
---
name: sdlc-fluxo
description: Executa o fluxo SDLC completo (branch, código, testes, lint, revisão, commit, push e PR). Use quando o usuário pedir para entregar uma feature, correção ou documentação de ponta a ponta.
---

# Fluxo SDLC Automático

## Travas de Segurança
- Nunca commitar ou fazer push direto na `main`.
- Nunca incluir senhas, tokens, chaves de API ou dados pessoais reais.
- Parar e avisar o usuário se `ruff check .` ou `pytest -v` falharem ou se faltar autenticação no `gh`.

## Fluxo (executar em ordem, sem pular)
1. **Sincronizar e criar branch:** atualizar `main` (`git switch main` + `git pull`) e criar branch `feat/<nome>`, `fix/<nome>` ou `docs/<nome>`.
2. **Ler contexto:** ler `AGENTS.md` (ou `CLAUDE.md`) e apenas os arquivos ligados à tarefa.
3. **Implementar:** escrever a alteração mínima e limpa.
4. **Testar e validar:** criar ou atualizar testes e rodar `ruff check .` e `pytest -v`.
5. **Revisar:** conferir `git status` e `git diff` para garantir que não há sobra ou segredo exposto.
6. **Commit e Push:** rodar `git add`, `git commit -m "<tipo>: <resumo>"` e `git push -u origin <branch>`.
7. **Abrir PR:** rodar `gh pr create` com título claro, resumo do que mudou e saída real dos testes.
8. **Merge (opcional):** rodar `gh pr merge` **somente se o usuário pediu explicitamente** para concluir o PR.

## Saída Final Obrigatória
- Branch criada e hash do commit
- Resultado real de `ruff check .` e `pytest -v`
- Link do PR criado (e status do merge, se solicitado)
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
