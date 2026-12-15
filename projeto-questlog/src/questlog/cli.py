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
