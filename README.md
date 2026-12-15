# Guia Completo de SDLC com Python (do Zero à IA + MCPs)

Bem-vindo! Se você já abriu um arquivo `.py`, escreveu umas linhas e pensou *"beleza, e agora? Como eu transformo isso em um projeto de verdade sem quebrar tudo?"*, este guia foi feito para você.

Aqui você vai aprender o **SDLC** (*Software Development Life Cycle*, ou **Ciclo de Vida de Desenvolvimento de Software**) na prática, construindo um projeto real em Python chamado **QuestLog** — um diário de missões com sistema de XP e níveis estilo RPG no terminal.

---

## O que é SDLC? (A analogia da casa e do jogo)

Muita gente acha que programar é só sentar e sair digitando código. Mas imagine tentar construir uma casa sem planta, sem saber onde ficam os canos e sem testar se o chuveiro vaza antes de morar nela. Ou imagine lançar um jogo sem planejar as fases, sem salvar o progresso e sem testar se o personagem atravessa a parede!

**SDLC** é o "mapa de fases" que programadores profissionais usam para criar software de um jeito organizado, seguro e sem dor de cabeça. Ele funciona em **ciclo** (como uma roda que gira): quando você lança uma versão, os jogadores/usuários usam, você descobre melhorias ou bugs e começa a próxima rodada!

```mermaid
flowchart TD
    P["1. Planejamento (Ideia e Backlog)"] --> D["2. Design e Arquitetura (Planta do Projeto)"]
    D --> G["3. Git e Setup (Ambiente Virtual e Branch)"]
    G --> C["4. Desenvolvimento (Código Python Limpo)"]
    C --> T["5. Testes e Qualidade (Pytest e Ruff)"]
    T --> R["6. Code Review e Pull Request"]
    R --> CI["7. CI/CD (Robô Automático de Testes)"]
    CI --> DP["8. Deploy e Release (Versão v1.0.0)"]
    DP --> M["9. Monitoramento e Manutenção (Logs e Bugs)"]
    M -->|"Nova ideia ou correção"| P
```

---

## O que tem neste repositório?

Você tem **duas trilhas completas** e um projeto pronto para comparar:

1. **[01-tutorial-sdlc-normal.md](./01-tutorial-sdlc-normal.md) — Trilha 1: Modo Normal (Sem IA)**
   - Você faz **cada passo na mão**: Git, ambiente virtual, código Python, testes com `pytest`, verificação de estilo com `ruff`, Pull Request, robô no GitHub Actions, Release e correção de bugs.
   - **Por que fazer esta primeiro?** Porque você entende de verdade o que acontece por baixo dos panos.

2. **[02-tutorial-sdlc-com-ai-e-mcps.md](./02-tutorial-sdlc-com-ai-e-mcps.md) — Trilha 2: Modo com AI Assistant + MCPs**
   - Você vira o **piloto** e usa uma IA como **copiloto**, conectando ferramentas reais (GitHub, documentação atualizada, navegador, banco de dados, monitoramento) através do **MCP (Model Context Protocol)**.
   - Mostra exatamente **quais MCPs usar em cada fase do SDLC**, como configurar um arquivo `AGENTS.md`, prompts prontos e o que conferir antes de aceitar o código da IA.

3. **[03-glossario-e-cola-de-comandos.md](./03-glossario-e-cola-de-comandos.md) — Glossário e Cola Rápida**
   - Dicionário com todas as palavras difíceis traduzidas para português simples + cola de comandos Git, Python, `pytest`, `ruff` e templates de prompts.

4. **[04-mindmap-git-github.md](./04-mindmap-git-github.md) — Mapa Mental: Git e GitHub**
   - Fluxo visual do zero até o Merge do PR, incluindo o ciclo passo a passo para resolver conflitos.

5. **[05-guia-rapido-skills-e-rules.md](./05-guia-rapido-skills-e-rules.md) — Guia Rápido: Skills e Rules (Cursor, Claude Code e VS Code)**
   - Passo a passo direto, templates prontos de Rules e Skill completa de SDLC (com mapa mental de triagem, TDD, loops de engenharia/blocker e padrões atuais).

6. **[projeto-questlog/](./projeto-questlog/) — Projeto Prático de Referência**
   - O código completo e funcional do **QuestLog**, pronto para rodar e comparar com o tutorial.

---

## Por onde começar?

1. **Comece pela [Trilha 1 (Modo Normal)](./01-tutorial-sdlc-normal.md)**. Mesmo que você já use IA, aprender os comandos básicos de Git e testes na mão evita que você fique perdido quando algo der errado.
2. Depois de terminar a Trilha 1, vá para a **[Trilha 2 (Modo com AI + MCPs)](./02-tutorial-sdlc-com-ai-e-mcps.md)** para aprender a trabalhar muito mais rápido sem perder o controle do projeto.
3. Sempre que esquecer um comando ou uma palavra técnica, consulte o **[Glossário e Cola Rápida](./03-glossario-e-cola-de-comandos.md)**.
4. Para revisar rapidamente como criar um repositório, abrir PR e resolver conflitos, veja o **[Mapa Mental: Git e GitHub](./04-mindmap-git-github.md)**.
5. Para automatizar seus fluxos (como rodar todo o SDLC em um único comando) no Cursor, Claude Code ou VS Code, consulte o **[Guia Rápido: Skills e Rules](./05-guia-rapido-skills-e-rules.md)**.

Bora começar sua primeira missão!
