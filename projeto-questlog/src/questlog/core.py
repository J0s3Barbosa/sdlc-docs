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
