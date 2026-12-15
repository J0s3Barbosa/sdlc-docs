# Mapa Mental: Fluxo Inicial no Git e GitHub (do Repo ao Merge + Conflitos)

Este guia visual resume todo o caminho que você percorre no **Git e no GitHub**: desde criar o repositório até fechar um Pull Request (PR), incluindo o **ciclo de resolução de conflitos e merge**.

---

## 1. Mapa Visual (Fluxo + Ciclo de Conflitos)

```mermaid
flowchart TD
    START(["Início: Fluxo Git e GitHub"]) --> GH["1. Ir ao GitHub (github.com)"]
    GH --> REPO["2. Criar Repositório (New repository)"]
    REPO --> CLONE["3. Clonar Local (git clone URL)"]
    CLONE --> BRANCH["4. Criar Branch (git switch -c feat/nome)"]
    BRANCH --> EDIT["5. Programar e Testar (pytest / ruff)"]
    EDIT --> COMMIT["6. Commit (git add . + git commit -m 'feat: ...')"]
    COMMIT --> PUSH["7. Push (git push -u origin feat/nome)"]
    PUSH --> PR["8. Criar Pull Request no GitHub (feat/nome → main)"]
    PR --> CHECK{"Deu conflito com a main?"}

    CHECK -->|"Não (Tudo verde!)"| MERGE["9. Merge e Completar PR no GitHub"]
    MERGE --> CLEAN["10. Atualizar local (git switch main + git pull + apagar branch)"]
    CLEAN -->|"Próxima tarefa"| BRANCH

    CHECK -->|"Sim (Conflito!)"| C1["C1. Atualizar main local (git switch main + git pull)"]
    C1 --> C2["C2. Trazer main para sua branch (git switch feat/nome + git merge main)"]
    C2 --> C3["C3. Abrir arquivo com conflito e escolher o código certo"]
    C3 --> C4["C4. Remover marcadores de conflito e rodar testes"]
    C4 --> C5["C5. Salvar resolução (git add . + git commit + git push)"]
    C5 -->|"PR fica sem conflito"| PR
```

---

## 2. Mapa Mental em Árvore (Passo a Passo + Comandos)

```text
GIT & GITHUB DO ZERO AO MERGE
│
├── 1. NO GITHUB (Nuvem)
│   ├── Acessar github.com e entrar na sua conta
│   └── Clicar em "New" -> dar nome ao repo -> marcar "Add a README file" -> criar repositório
│       (marcar "Add a README file" já cria a branch main pronta para clonar!)
│
├── 2. NO SEU COMPUTADOR (Clone)
│   ├── Copiar a URL HTTPS do repositório
│   ├── git clone https://github.com/SEU-USUARIO/SEU-REPO.git
│   └── cd SEU-REPO
│
├── 3. TRABALHAR EM SEGURANÇA (Branch)
│   ├── Regra de ouro: nunca programar direto na main!
│   └── git switch -c feat/minha-novidade
│
├── 4. SALVAR CHECKPOINT (Commit)
│   ├── Alterar arquivos e rodar testes
│   ├── git status                         (ver o que mudou)
│   ├── git add .                          (preparar arquivos)
│   └── git commit -m "feat: explica o que fez"
│
├── 5. ENVIAR PARA A NUVEM (Push)
│   └── git push -u origin feat/minha-novidade
│
├── 6. PEDIR REVISÃO (Pull Request / PR)
│   ├── No GitHub, clicar em "Compare & pull request"
│   ├── Base: main  <--  Compare: feat/minha-novidade
│   ├── Escrever título e resumo do que mudou
│   └── Aguardar revisão e testes automáticos (CI) ficarem verdes
│
├── 7. SE DER CONFLITO? (Ciclo de Resolução de Conflitos)
│   │   (Acontece quando a main mudou nas mesmas linhas que você!)
│   ├── Passo 1: git switch main
│   ├── Passo 2: git pull origin main      (baixa a main atualizada)
│   ├── Passo 3: git switch feat/minha-novidade
│   ├── Passo 4: git merge main            (junta a main na sua branch -> Git aponta o conflito)
│   ├── Passo 5: Abrir o arquivo no VS Code e decidir o que fica:
│   │            <<<<<<< HEAD              <-- seu código
│   │            =======
│   │            >>>>>>> main              <-- código que estava na main
│   │            (apagar essas 3 linhas marcadoras depois de escolher!)
│   ├── Passo 6: Rodar os testes de novo (garantir que não quebrou nada)
│   ├── Passo 7: git add .
│   ├── Passo 8: git commit -m "fix: resolve conflito com a main"
│   └── Passo 9: git push                  (o PR no GitHub atualiza sozinho e libera o Merge!)
│
└── 8. FINALIZAR (Merge e Completar PR)
    ├── No GitHub: clicar em "Merge pull request" -> "Confirm merge"
    ├── Opcional no GitHub: clicar em "Delete branch"
    └── De volta ao seu computador:
        ├── git switch main
        ├── git pull origin main           (traz o merge para sua main local)
        └── git branch -d feat/minha-novidade  (limpa a branch antiga)
```

---

**Quer ver como isso se encaixa no projeto inteiro?** Volte para o [README.md](./README.md) ou consulte a [Cola de Comandos](./03-glossario-e-cola-de-comandos.md).
