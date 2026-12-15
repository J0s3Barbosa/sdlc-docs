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
