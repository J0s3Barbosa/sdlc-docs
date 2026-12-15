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
