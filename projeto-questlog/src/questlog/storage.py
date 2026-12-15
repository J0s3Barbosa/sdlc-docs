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
