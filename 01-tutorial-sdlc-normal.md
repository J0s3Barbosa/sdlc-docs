# Trilha 1: Tutorial Completo de SDLC com Python (Modo Normal)

Neste tutorial você vai construir do zero o **QuestLog** — um programa de terminal em Python onde você cadastra missões (como *"Estudar 30 min de matemática"* ou *"Fazer commit no GitHub"*), ganha **XP** ao concluí-las e sobe de **nível** como em um RPG.

Mais importante que o código: você vai passar por **todas as 9 fases do SDLC** exatamente como acontece em times de tecnologia de verdade, explicado passo a passo.

> **Dica de leitura:** Toda vez que aparecer uma palavra em inglês ou termo técnico novo, vamos explicar o significado na hora. Se quiser revisar depois, tem um dicionário completo em [03-glossario-e-cola-de-comandos.md](./03-glossario-e-cola-de-comandos.md).

---

## Fase 0 — Preparando a Mochila (Pré-requisitos)

Antes de entrar na masmorra, você precisa conferir seus equipamentos:

1. **Python 3.10 ou superior** (recomendado 3.12+):
   - Baixe em [python.org](https://www.python.org/downloads/).
   - **Atenção no Windows:** na primeira tela do instalador, marque a caixinha **"Add python.exe to PATH"**! Sem isso o terminal não encontra o `python`.
2. **Git** (nosso sistema de "save game" do código):
   - Baixe em [git-scm.com](https://git-scm.com/).
3. **VS Code** (editor de código gratuito) ou outro editor de sua preferência.
4. **Conta gratuita no GitHub** ([github.com](https://github.com)).

Abra o terminal (PowerShell no Windows, ou Terminal no Linux/macOS) e confirme que tudo está funcionando:

```bash
python --version
git --version
```

Agora configure seu nome e e-mail no Git (é assim que o Git assina quem fez cada alteração):

```bash
git config --global user.name "Seu Apelido ou Nome"
git config --global user.email "seu-email@exemplo.com"
```

---

## Fase 1 — Planejamento (Ideia, Requisitos e Backlog)

Nenhum programador experiente abre o editor e sai digitando código sem saber o que quer construir. Primeiro a gente transforma a ideia em **tarefas pequenas e claras**.

### 1.1 Escrevendo Histórias de Usuário (*User Stories*)
Uma *User Story* é uma frase simples dizendo **quem quer**, **o que quer** e **para quê**:

- *"Como jogador, eu quero adicionar uma missão com título e XP, para organizar o que preciso fazer."*
- *"Como jogador, eu quero marcar uma missão como concluída, para ganhar o XP dela."*
- *"Como jogador, eu quero ver meu nível atual e quanto XP falta para o próximo nível, para acompanhar minha evolução."*

### 1.2 Critérios de Aceitação (Como saber se ficou pronto?)
Para a regra do jogo não virar bagunça, combinamos os números antes:
- Cada **100 XP** sobe **1 nível** (0–99 XP = Nível 1; 100–199 XP = Nível 2; 200–299 XP = Nível 3...).
- Não pode criar missão sem título ou com XP menor ou igual a 0.
- Não pode concluir a mesma missão duas vezes para "farmar" XP infinito!

### 1.3 Backlog e Quadro Kanban (Issues no GitHub)
**Backlog** é a lista de coisas para fazer. No GitHub, cada item dessa lista vira uma **Issue** (um cartão de tarefa). Você pode organizar as Issues em um quadro **Kanban** com 3 colunas:

| A Fazer (*To Do*) | Fazendo (*In Progress*) | Feito (*Done*) |
| :--- | :--- | :--- |
| #1 Criar regras de XP e níveis | #2 Criar salvamento em JSON | #0 Configurar repositório |
| #3 Criar comandos no terminal | | |

---

## Fase 2 — Design e Arquitetura (A Planta da Casa)

Agora desenhamos como o código vai se organizar **antes** de escrever os arquivos. Uma regra de ouro da programação é **Separar Responsabilidades**: não misture cálculo de XP com `print()` no terminal nem com gravação de arquivo.

```mermaid
flowchart LR
    U["Você no Terminal"] --> CLI["cli.py (Lê comandos e mostra texto)"]
    CLI --> CORE["core.py (Regras de XP, Nível e Missões)"]
    CLI --> STORAGE["storage.py (Lê e salva quests.json)"]
    STORAGE --> JSON[("quests.json (Save Game)")]
```

Por que separar assim é genial?
- Fica muito fácil testar o `core.py` sem precisar digitar comandos no terminal.
- Se amanhã você quiser transformar o QuestLog em um site ou bot do Discord, você reaproveita o `core.py` inteiro!

### Estrutura de pastas do projeto

```text
projeto-questlog/
├── .github/
│   └── workflows/
│       └── ci.yml           # Robô automático de testes no GitHub (criado na Fase 7)
├── src/
│   └── questlog/
│       ├── __init__.py      # Marca a pasta como pacote Python
│       ├── __main__.py      # Permite rodar `python -m questlog`
│       ├── core.py          # Regras puras de XP e missões
│       ├── storage.py       # Salvar/carregar arquivo JSON
│       └── cli.py           # Comandos no terminal
├── tests/
│   └── test_core.py         # Testes automatizados com pytest
├── .gitignore               # Lista de arquivos que o Git deve ignorar
└── pyproject.toml           # Ficha técnica e dependências do projeto
```

### Formato do arquivo de save (`quests.json`)
Cada missão será guardada como uma lista de dicionários assim:

```json
[
  {
    "id": 1,
    "titulo": "Aprender Git",
    "xp": 60,
    "concluida": true
  }
]
```

---

## Fase 3 — Ambiente Virtual e Git (A Mochila e o Save Game)

Crie a pasta do projeto e entre nela:

```bash
mkdir projeto-questlog
cd projeto-questlog
```

### 3.1 Criando o Ambiente Virtual (`venv`)
Imagine que você tem dois projetos: um usa a versão antiga de uma biblioteca e o outro usa a versão nova. Se instalar tudo no Python global do computador, um projeto pode quebrar o outro.

O **`venv`** cria uma "mochila isolada" só para este projeto!

**No Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(Se o PowerShell bloquear scripts na primeira vez, rode `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente ativar de novo.)*

**No Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Quando der certo, aparece `(.venv)` no começo da linha do terminal!

### 3.2 Iniciando o Git e criando o `.gitignore`
Inicie o repositório Git e já configure a branch principal como `main`:

```bash
git init -b main
```

Antes de salvar qualquer coisa no Git, crie o arquivo **`.gitignore`**. Ele diz ao Git o que **NUNCA** deve ir para a nuvem (arquivos temporários, a pasta `.venv` gigante e principalmente arquivos `.env` com senhas):

```gitignore
# Ambientes virtuais e caches do Python
.venv/
venv/
__pycache__/
*.pyc
*.pyo
.pytest_cache/
.ruff_cache/

# Empacotamento
*.egg-info/
dist/
build/

# Segredos e variáveis locais (NUNCA suba isso para o GitHub!)
.env
.env.local

# Arquivo de save gerado localmente durante testes manuais
quests.json
```

### 3.3 Entendendo Branches e o Fluxo de Trabalho (GitHub Flow)
Pense assim:
- **Repositório (`repo`)**: a pasta inteira do seu projeto com histórico completo.
- **`main`**: a linha do tempo oficial do jogo. Ela deve estar **sempre funcionando**.
- **Branch**: um "universo paralelo" onde você cria uma novidade sem estragar a `main`.
- **Commit**: um *checkpoint* (ponto de salvamento) com uma mensagem explicando o que mudou.

Primeiro, faça o commit inicial na `main` com o `.gitignore`:

```bash
git status
git add .gitignore
git commit -m "chore: adiciona .gitignore inicial"
```

> **Dica — Padrão de mensagens (Conventional Commits):**
> Comece seus commits com um prefixo curto para todo mundo bater o olho e entender:
> - `feat:` nova funcionalidade (ex: `feat: cria sistema de xp e niveis`)
> - `fix:` correção de bug (ex: `fix: impede xp negativo`)
> - `test:` adição ou ajuste de testes
> - `docs:` documentação
> - `chore:` configuração, `.gitignore`, ferramentas

Agora, **saia da `main`** e crie uma branch para desenvolver a primeira versão do QuestLog:

```bash
git switch -c feat/sistema-xp
```

### 3.4 Como não entrar em pânico no Git (Comandos de socorro)
- `git status`: mostra o que foi alterado e em qual branch você está.
- `git diff`: mostra linha por linha o que você mudou antes de commitar.
- `git restore nome_do_arquivo.py`: desfaz alterações não commitadas em um arquivo (cuidado: apaga o que você não salvou!).

---

## Fase 4 — Desenvolvimento (Escrevendo Python Limpo)

Vamos criar os arquivos do projeto dentro de `projeto-questlog/`. Todos os arquivos abaixo são exatamente os mesmos da pasta de referência [`projeto-questlog/`](./projeto-questlog/).

### 4.1 A ficha técnica do projeto: `pyproject.toml`
Crie o arquivo `pyproject.toml` na raiz da pasta `projeto-questlog/`:

```toml
[build-system]
requires = ["setuptools>=68.0"]
build-backend = "setuptools.build_meta"

[project]
name = "questlog"
version = "1.0.0"
description = "Rastreador de missões e XP estilo RPG no terminal para aprender SDLC com Python."
requires-python = ">=3.10"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "ruff>=0.6",
]

[project.scripts]
questlog = "questlog.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

[tool.ruff]
line-length = 88
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "I", "W"]
```

### 4.2 Criando o pacote em `src/questlog/`

Crie o arquivo `src/questlog/__init__.py`:

```python
"""Pacote QuestLog — rastreador de missões e XP estilo RPG."""

from questlog.core import (
    XP_POR_NIVEL,
    adicionar_missao,
    calcular_nivel,
    calcular_xp_total,
    concluir_missao,
    resumo_jogador,
)

__version__ = "1.0.0"

__all__ = [
    "XP_POR_NIVEL",
    "__version__",
    "adicionar_missao",
    "calcular_nivel",
    "calcular_xp_total",
    "concluir_missao",
    "resumo_jogador",
]
```

Agora crie `src/questlog/core.py` com as regras puras do jogo. Repare em três boas práticas importantes aqui:
1. **Type hints** (`def calcular_nivel(xp_total: int) -> int`): deixam claro o tipo que entra e sai de cada função.
2. **Docstrings** (`"""..."""`): explicam o que a função faz.
3. **Validações com `ValueError`**: em vez de deixar o programa quebrar lá na frente com dados errados, avisamos o erro na hora.

```python
"""Regras centrais do QuestLog (cálculo de XP, níveis e missões)."""

import logging
from typing import Any

logger = logging.getLogger(__name__)

XP_POR_NIVEL = 100


def calcular_nivel(xp_total: int) -> int:
    """Calcula o nível do jogador com base no XP acumulado.

    Cada 100 pontos de XP sobem 1 nível, começando no nível 1.
    """
    if xp_total < 0:
        raise ValueError("XP total não pode ser negativo.")
    return (xp_total // XP_POR_NIVEL) + 1


def calcular_xp_total(missoes: list[dict[str, Any]]) -> int:
    """Soma o XP apenas das missões já concluídas."""
    return sum(int(m["xp"]) for m in missoes if m.get("concluida"))


def adicionar_missao(
    missoes: list[dict[str, Any]],
    titulo: str,
    xp: int,
) -> dict[str, Any]:
    """Cria e adiciona uma nova missão pendente na lista de missões."""
    titulo_limpo = titulo.strip()
    if not titulo_limpo:
        raise ValueError("O título da missão não pode ficar vazio.")
    if xp <= 0:
        raise ValueError("O XP da missão deve ser maior que zero.")

    proximo_id = max((int(m["id"]) for m in missoes), default=0) + 1
    nova_missao: dict[str, Any] = {
        "id": proximo_id,
        "titulo": titulo_limpo,
        "xp": xp,
        "concluida": False,
    }
    missoes.append(nova_missao)
    logger.info("Missão criada: #%s '%s' (+%s XP)", proximo_id, titulo_limpo, xp)
    return nova_missao


def concluir_missao(
    missoes: list[dict[str, Any]],
    missao_id: int,
) -> dict[str, Any]:
    """Marca uma missão existente como concluída e retorna a missão."""
    for missao in missoes:
        if int(missao["id"]) == missao_id:
            if missao.get("concluida"):
                raise ValueError(f"A missão #{missao_id} já foi concluída antes.")
            missao["concluida"] = True
            logger.info("Missão #%s concluída (+%s XP)", missao_id, missao["xp"])
            return missao

    raise ValueError(f"Missão #{missao_id} não encontrada.")


def resumo_jogador(missoes: list[dict[str, Any]]) -> dict[str, int]:
    """Retorna um resumo com XP total, nível atual e progresso de missões."""
    xp_total = calcular_xp_total(missoes)
    nivel = calcular_nivel(xp_total)
    concluidas = sum(1 for m in missoes if m.get("concluida"))
    total = len(missoes)
    xp_proximo_nivel = XP_POR_NIVEL - (xp_total % XP_POR_NIVEL)
    return {
        "xp_total": xp_total,
        "nivel": nivel,
        "total_missoes": total,
        "concluidas": concluidas,
        "pendentes": total - concluidas,
        "xp_proximo_nivel": xp_proximo_nivel,
    }
```

Crie `src/questlog/storage.py` para ler e gravar o arquivo JSON:

```python
"""Leitura e gravação das missões em arquivo JSON."""

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


def carregar_missoes(caminho: Path) -> list[dict[str, Any]]:
    """Carrega a lista de missões de um arquivo JSON UTF-8."""
    if not caminho.exists():
        logger.info("Arquivo %s ainda não existe; iniciando lista vazia.", caminho)
        return []

    conteudo = caminho.read_text(encoding="utf-8")
    if not conteudo.strip():
        return []

    dados = json.loads(conteudo)
    if not isinstance(dados, list):
        raise ValueError("O arquivo de missões precisa conter uma lista JSON.")
    return dados


def salvar_missoes(caminho: Path, missoes: list[dict[str, Any]]) -> None:
    """Salva a lista de missões em um arquivo JSON UTF-8 formatado."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    texto = json.dumps(missoes, ensure_ascii=False, indent=2)
    caminho.write_text(texto, encoding="utf-8")
    logger.info("Arquivo %s atualizado com %s missão(ões).", caminho, len(missoes))
```

Crie `src/questlog/cli.py` para os comandos de terminal (`add`, `list`, `done`, `status`):

```python
"""Interface de linha de comando (CLI) do QuestLog."""

import argparse
import logging
import sys
from pathlib import Path

from questlog.core import adicionar_missao, concluir_missao, resumo_jogador
from questlog.storage import carregar_missoes, salvar_missoes

ARQUIVO_PADRAO = Path("quests.json")


def configurar_logs(verbose: bool = False) -> None:
    """Configura o formato padrão de logs da aplicação."""
    nivel = logging.INFO if verbose else logging.WARNING
    logging.basicConfig(
        level=nivel,
        format="%(levelname)s | %(name)s | %(message)s",
    )


def criar_parser() -> argparse.ArgumentParser:
    """Cria o analisador de comandos do terminal."""
    parser = argparse.ArgumentParser(
        prog="questlog",
        description="QuestLog — seu diário de missões e XP no terminal.",
    )
    parser.add_argument(
        "--arquivo",
        type=Path,
        default=ARQUIVO_PADRAO,
        help="Caminho do arquivo JSON de save (padrão: quests.json).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Mostra logs detalhados de execução.",
    )

    subcomandos = parser.add_subparsers(dest="comando", required=True)

    cmd_add = subcomandos.add_parser("add", help="Adiciona uma nova missão.")
    cmd_add.add_argument("titulo", help="Nome da missão.")
    cmd_add.add_argument(
        "--xp",
        type=int,
        default=50,
        help="Pontos de XP ao concluir (padrão: 50).",
    )

    subcomandos.add_parser("list", help="Lista todas as missões.")

    cmd_done = subcomandos.add_parser("done", help="Marca uma missão como concluída.")
    cmd_done.add_argument("id", type=int, help="Número ID da missão.")

    subcomandos.add_parser("status", help="Mostra seu nível e XP atual.")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Ponto de entrada principal da CLI."""
    parser = criar_parser()
    args = parser.parse_args(argv)
    configurar_logs(verbose=args.verbose)

    try:
        missoes = carregar_missoes(args.arquivo)

        if args.comando == "add":
            missao = adicionar_missao(missoes, args.titulo, args.xp)
            salvar_missoes(args.arquivo, missoes)
            print(
                f"Missão #{missao['id']} criada: "
                f"{missao['titulo']} (+{missao['xp']} XP)"
            )
            return 0

        if args.comando == "list":
            if not missoes:
                print("Nenhuma missão cadastrada ainda. Use 'questlog add'!")
                return 0
            for m in missoes:
                marca = "[x]" if m.get("concluida") else "[ ]"
                print(f"{marca} #{m['id']} - {m['titulo']} ({m['xp']} XP)")
            return 0

        if args.comando == "done":
            missao = concluir_missao(missoes, args.id)
            salvar_missoes(args.arquivo, missoes)
            resumo = resumo_jogador(missoes)
            print(
                f"Parabéns! Missão #{missao['id']} concluída (+{missao['xp']} XP). "
                f"Nível atual: {resumo['nivel']} ({resumo['xp_total']} XP)."
            )
            return 0

        if args.comando == "status":
            resumo = resumo_jogador(missoes)
            print(
                f"Nível {resumo['nivel']} | XP Total: {resumo['xp_total']} | "
                f"Concluídas: {resumo['concluidas']}/{resumo['total_missoes']} | "
                f"Faltam {resumo['xp_proximo_nivel']} XP para o próximo nível"
            )
            return 0

    except ValueError as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

E crie `src/questlog/__main__.py`:

```python
"""Permite executar o pacote com `python -m questlog`."""

from questlog.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
```

Agora que o `pyproject.toml` e a pasta `src/questlog/` já existem, instale o projeto em **modo editável** (`-e`) junto com as ferramentas de desenvolvimento (`pytest` para testar e `ruff` para revisar o código):

```bash
pip install -e ".[dev]"
```

### 4.3 Testando manualmente e verificando o estilo (PEP 8 + Ruff)
Teste seu programa no terminal agora!

```bash
questlog add "Aprender Git" --xp 60
questlog add "Criar testes" --xp 60
questlog list
questlog done 1
questlog done 2
questlog status
```

Você deve ver a progressão até o **Nível 2 (120 XP)**!

Agora passe o **Ruff** (nosso "corretor ortográfico" do Python que verifica estilo PEP 8, imports não usados e erros bobos):

```bash
ruff check .
ruff format --check .
```

Se o `ruff` reclamar de formatação, `ruff format .` arruma automaticamente os espaços e quebras de linha!

---

## Fase 5 — Testes e Qualidade (QA)

Testar manualmente digitando comandos funciona no primeiro dia, mas quando o projeto cresce fica impossível testar tudo na mão toda vez que você muda uma linha.

Por isso escrevemos **testes automatizados** com o `pytest`: código Python que testa o seu próprio código em menos de 1 segundo!

Crie `tests/test_core.py`:

```python
"""Testes unitários das regras centrais do QuestLog."""

import pytest

from questlog.core import (
    adicionar_missao,
    calcular_nivel,
    concluir_missao,
    resumo_jogador,
)


def test_calcular_nivel_progride_a_cada_100_xp() -> None:
    assert calcular_nivel(0) == 1
    assert calcular_nivel(99) == 1
    assert calcular_nivel(100) == 2
    assert calcular_nivel(250) == 3


def test_calcular_nivel_rejeita_xp_negativo() -> None:
    with pytest.raises(ValueError, match="negativo"):
        calcular_nivel(-10)


def test_adicionar_missao_cria_com_id_sequencial() -> None:
    missoes: list[dict] = []
    m1 = adicionar_missao(missoes, "  Aprender Git  ", 50)
    m2 = adicionar_missao(missoes, "Escrever testes", 60)

    assert m1 == {"id": 1, "titulo": "Aprender Git", "xp": 50, "concluida": False}
    assert m2["id"] == 2
    assert len(missoes) == 2


@pytest.mark.parametrize(
    ("titulo", "xp"),
    [
        ("", 50),
        ("   ", 50),
        ("Missão válida", 0),
        ("Missão válida", -20),
    ],
)
def test_adicionar_missao_valida_entradas(titulo: str, xp: int) -> None:
    with pytest.raises(ValueError):
        adicionar_missao([], titulo, xp)


def test_concluir_missao_e_resumo_jogador() -> None:
    missoes: list[dict] = []
    adicionar_missao(missoes, "Criar repo", 60)
    adicionar_missao(missoes, "Rodar pytest", 60)

    concluir_missao(missoes, 1)
    concluir_missao(missoes, 2)

    resumo = resumo_jogador(missoes)
    assert resumo == {
        "xp_total": 120,
        "nivel": 2,
        "total_missoes": 2,
        "concluidas": 2,
        "pendentes": 0,
        "xp_proximo_nivel": 80,
    }


def test_concluir_missao_inexistente_ou_repetida_falha() -> None:
    missoes: list[dict] = []
    adicionar_missao(missoes, "Fazer commit", 50)
    concluir_missao(missoes, 1)

    with pytest.raises(ValueError, match="já foi concluída"):
        concluir_missao(missoes, 1)

    with pytest.raises(ValueError, match="não encontrada"):
        concluir_missao(missoes, 99)
```

Rode os testes com:

```bash
pytest -v
```

- **Tudo verde (`PASSED`)?** Maravilha!
- **Algo vermelho (`FAILED`)?** O `pytest` mostra exatamente a linha que falhou, o valor esperado e o valor que seu código devolveu.

Salve tudo no Git em um ou mais commits organizados:

```bash
git status
git add pyproject.toml src/ tests/
git commit -m "feat: implementa nucleo, cli, armazenamento e testes do QuestLog"
```

---

## Fase 6 — Code Review e Pull Request (PR)

Agora queremos juntar nossa branch `feat/sistema-xp` na branch principal `main`. Em vez de misturar direto, enviamos para o GitHub e abrimos um **Pull Request (PR)** — que é um "pedido de revisão" antes do código entrar na `main`.

### 6.1 Conectando ao GitHub e enviando sua branch
1. Crie um repositório vazio no GitHub (sem marcar "Add a README", pois já temos arquivos locais) chamado `projeto-questlog`.
2. Conecte seu repositório local ao remoto (`origin`) e suba a `main` e sua branch:

```bash
git remote add origin https://github.com/SEU-USUARIO/projeto-questlog.git
git push -u origin main
git push -u origin feat/sistema-xp
```

> **Dica de primeiro acesso:** no primeiro `git push`, o Git abre uma janela do navegador para você entrar na sua conta do GitHub (o GitHub não aceita mais senha digitada direto no terminal).
>
> **Para visualizar todo o fluxo de Git/GitHub (incluindo como resolver conflitos):** veja o mapa mental em [04-mindmap-git-github.md](./04-mindmap-git-github.md).

### 6.2 Abrindo o Pull Request e fazendo Auto-Revisão
No GitHub, clique em **"Compare & pull request"** e preencha uma descrição clara:

```markdown
## O que foi feito?
- Criado o pacote `questlog` com regras de XP e nível (`core.py`), save em JSON (`storage.py`) e comandos no terminal (`cli.py`).
- Adicionados testes unitários com `pytest` cobrindo caminhos felizes e erros esperados.

## Como testar?
1. `ruff check .`
2. `pytest -v`
3. `questlog add "Teste" --xp 100` e `questlog done 1`
```

Antes de clicar em **Merge**, faça seu próprio **Code Review** na aba *Files changed*:
- Tem alguma senha, token ou dado pessoal vazando? (Se sim, apague!)
- Tem `print()` esquecido dentro de `core.py`?
- Os testes passaram?

Clique em **Merge pull request** e depois atualize seu computador local:

```bash
git switch main
git pull origin main
git branch -d feat/sistema-xp
```

---

## Fase 7 — CI/CD (O Robô Automático no GitHub)

E se um dia você esquecer de rodar `pytest` ou `ruff` antes de dar Merge? A solução é configurar **CI (Integração Contínua)**: um robô gratuito no **GitHub Actions** que liga um computador na nuvem, baixa seu código e roda os testes automaticamente a cada `push` ou `pull_request`!

Crie uma nova branch:

```bash
git switch -c ci/github-actions
```

Crie o arquivo `.github/workflows/ci.yml`:

```yaml
name: CI - Qualidade e Testes

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  qualidade-e-testes:
    runs-on: ubuntu-latest

    steps:
      - name: Baixar código do repositório
        uses: actions/checkout@v4

      - name: Configurar Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Instalar dependências de desenvolvimento
        run: |
          python -m pip install --upgrade pip
          pip install -e ".[dev]"

      - name: Verificar estilo e erros com Ruff
        run: ruff check .

      - name: Rodar testes automatizados com Pytest
        run: pytest -v
```

Salve no Git e suba a branch para abrir o Pull Request:

```bash
git add .github/workflows/ci.yml
git commit -m "ci: adiciona workflow de ruff e pytest no GitHub Actions"
git push -u origin ci/github-actions
```

Abra o PR no GitHub e olhe a mágica acontecer na aba **Checks** do PR (e na aba **Actions** do GitHub): um sinal verde aparece mostrando que o robô aprovou seu código! Depois faça o merge para a `main` e dê `git pull origin main`.

*(E o **CD — Entrega/Deploy Contínuo**? É quando, depois do sinal verde da CI, outro passo automático do robô publica o pacote no PyPI ou atualiza o site no ar!)*

---

## Fase 8 — Deploy, Empacotamento e Release (`v1.0.0`)

Agora que o projeto está testado na `main`, é hora de **lançar a versão oficial** para o mundo (ou para você usar no dia a dia)!

### 8.1 Versionamento Semântico (`MAJOR.MINOR.PATCH`)
Sabe quando um jogo lança a atualização `v1.2.3`? Cada número tem um significado:
- **`MAJOR` (1.x.x)**: mudança grande que pode quebrar compatibilidade com versões antigas.
- **`MINOR` (x.1.x)**: novidade legal adicionada sem quebrar o que já funcionava (ex: novo comando `questlog badges`).
- **`PATCH` (x.x.1)**: apenas correção de bug (ex: arrumar um erro de conta).

Como é o nosso primeiro lançamento completo, vamos marcar a **`v1.0.0`** com uma **Tag** do Git:

```bash
git switch main
git pull origin main
git tag -a v1.0.0 -m "Primeira versão oficial do QuestLog"
git push origin v1.0.0
```

No GitHub, vá em **Releases → Draft a new release**, escolha a tag `v1.0.0`, dê um título como `QuestLog v1.0.0 — Lançamento Inicial` e clique em **Publish release**.

### 8.2 E quando o projeto for um Site ou API?
No QuestLog, o "deploy" é instalar o pacote (`pip install .`) ou baixar a Release. Quando você fizer um site ou API em Python (por exemplo, com **FastAPI**, **Flask** ou **Streamlit**), a fase de Deploy também inclui:
- Subir o servidor em uma plataforma na nuvem (como Render, Railway, Fly.io ou Cloud Run).
- Guardar senhas e chaves em **variáveis de ambiente** no painel do servidor (nunca escritas direto no código `.py`!).

---

## Fase 9 — Monitoramento, Logs e Manutenção (Fechando o Ciclo!)

O software foi lançado — mas o ciclo do SDLC não acaba aqui! Depois que as pessoas começam a usar:

### 9.1 Por que usar `logging` em vez de só `print()`?
Repare que em `core.py`, `storage.py` e `cli.py` usamos o módulo `logging` do Python!
- `print()` serve para conversar com o usuário na tela.
- `logging` serve para o **desenvolvedor** enxergar o que aconteceu por dentro quando der problema (`INFO`, `WARNING`, `ERROR`).

Experimente rodar o QuestLog com `--verbose`:

```bash
questlog --verbose add "Testar logs" --xp 30
```

Você vai ver mensagens de `INFO` mostrando passo a passo o que aconteceu por baixo dos panos:

```text
INFO | questlog.storage | Arquivo quests.json ainda não existe; iniciando lista vazia.
INFO | questlog.core | Missão criada: #1 'Testar logs' (+30 XP)
INFO | questlog.storage | Arquivo quests.json atualizado com 1 missão(ões).
Missão #1 criada: Testar logs (+30 XP)
```

Em sistemas grandes na nuvem, esses logs vão para painéis de monitoramento que avisam na hora se algo quebrar!

### 9.2 Como corrigir um bug do jeito profissional (Hotfix)
Suponha que alguém abriu uma Issue dizendo: *"Quando passo um arquivo JSON vazio, deu erro!"* (Aliás, já tratamos isso em `storage.py`, mas vamos imaginar um bug novo qualquer). O fluxo de manutenção é:
1. Abra uma **Issue** descrevendo o bug e como reproduzir.
2. Crie uma branch `fix/nome-do-bug` a partir da `main`.
3. **Escreva primeiro um teste no `pytest` que reproduz o bug** (o teste vai falhar — vermelho!).
4. Corrija o código até o teste passar (verde!).
5. Abra um Pull Request, espere a CI aprovar, faça Merge e lance a versão `v1.0.1`!

E assim a roda do SDLC gira de novo!

---

## Checklist Final do Estudante

Se você completou a Trilha 1, marque o que já domina:

- [ ] Sei transformar uma ideia em User Stories e Issues antes de programar.
- [ ] Sei organizar um projeto Python separando regras (`core.py`), dados (`storage.py`) e tela (`cli.py`).
- [ ] Sei criar um ambiente virtual (`.venv`) e proteger segredos no `.gitignore`.
- [ ] Sei criar branches, commits claros e abrir um Pull Request sem mexer direto na `main`.
- [ ] Sei rodar `ruff check .` e `pytest -v` para garantir qualidade antes de entregar.
- [ ] Sei configurar um robô automático no GitHub Actions (`.github/workflows/ci.yml`).
- [ ] Sei lançar uma versão (`v1.0.0`) e usar `logging` para investigar problemas.

**Próximo passo:** agora que você domina os fundamentos, vá para a **[Trilha 2: Modo com AI Assistant + MCPs](./02-tutorial-sdlc-com-ai-e-mcps.md)** e veja como turbinar todo esse processo com inteligência artificial!
