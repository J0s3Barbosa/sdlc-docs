# Manual do Projeto para AI Assistants (AGENTS.md)

Este arquivo funciona como um "manual de instruções" para qualquer AI Assistant que trabalhar neste repositório.

## Sobre o Projeto
- **Nome:** QuestLog
- **Linguagem:** Python 3.10+ (sem dependências externas em produção; apenas biblioteca padrão).
- **Arquitetura:**
  - `src/questlog/core.py`: regras de negócio puras (cálculo de nível, adicionar e concluir missões). Não faz I/O de arquivos nem `print()`.
  - `src/questlog/storage.py`: leitura e gravação de missões em arquivo JSON UTF-8.
  - `src/questlog/cli.py`: interface de linha de comando usando `argparse` e `logging`.
  - `tests/test_core.py`: testes automatizados com `pytest`.

## Regras Obrigatórias para a IA
1. **Nunca commitar ou fazer push direto na branch `main`.** Sempre crie ou use uma branch com prefixo `feat/`, `fix/`, `docs/` ou `test/`.
2. **Sempre mantenha a lógica separada da interface:** não coloque leitura de JSON ou `print()` dentro de `core.py`.
3. **Validações e tipos:** use *type hints* em todas as funções novas e valide entradas inválidas levantando `ValueError` com mensagens claras em português.
4. **Testes são obrigatórios:** toda nova função ou correção de bug precisa de testes correspondentes em `tests/` (caminho feliz + casos de borda).
5. **Verifique antes de declarar pronto:** rode `ruff check .` e `pytest -v` após editar código.
6. **Segurança e Privacidade:** nunca inclua senhas, tokens, chaves de API ou dados pessoais reais (CPF, e-mails reais, etc.) no código, testes ou commits.
