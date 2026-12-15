# QuestLog — Projeto Prático de Referência

O **QuestLog** é uma CLI (ferramenta de linha de comando) em Python onde você cadastra missões, ganha **XP** ao concluí-las e sobe de **nível** (1 nível a cada 100 XP). Ele serve como projeto prático de apoio ao guia de SDLC deste repositório.

> Para o passo a passo completo de como construir este projeto do zero (Modo Normal e Modo com AI + MCPs), consulte o **[Guia Principal](../README.md)**.

---

## Requisitos

- Python **3.10 ou superior** (testado em Python 3.12)

---

## Instalação e Configuração Local

1. Entre na pasta `projeto-questlog/` e crie um ambiente virtual:

   **Windows (PowerShell):**
   ```powershell
   cd projeto-questlog
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Linux / macOS:**
   ```bash
   cd projeto-questlog
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Instale o pacote em modo editável com as ferramentas de qualidade (`pytest` e `ruff`):

   ```bash
   pip install -e ".[dev]"
   ```

---

## Exemplos de Uso

```bash
questlog add "Aprender Git" --xp 60
questlog add "Escrever testes" --xp 60
questlog list
questlog done 1
questlog done 2
questlog status
```

Também é possível ativar logs detalhados com `--verbose` ou apontar outro arquivo de save com `--arquivo`:

```bash
questlog --verbose --arquivo meu_save.json add "Testar logs" --xp 30
```

---

## Qualidade e Testes

```bash
ruff check .
ruff format --check .
pytest -v
```
