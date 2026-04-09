"""
gradientes.py — Geração de gradientes para Fase 1.

Inclui gradientes horizontais, verticais, radiais e combinações.
"""

import numpy as np
from typing import List, Tuple

from src.canvas import criar_canvas
from src.palettes import gradiente_horizontal, gradiente_vertical, gradiente_radial, obter_paleta


def gerar_gradiente(
    direcao: str = "horizontal",
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "sunset",
    semente: int | None = None,
) -> np.ndarray:
    """
    Gera um canvas com gradiente na direção especificada.

    Args:
        direcao: "horizontal", "vertical" ou "radial".
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.

    Returns:
        Canvas numpy array com o gradiente.
    """
    canvas = criar_canvas(largura, altura)
    paleta = obter_paleta(paleta_nome)

    if direcao == "horizontal":
        gradiente_horizontal(canvas, paleta)
    elif direcao == "vertical":
        gradiente_vertical(canvas, paleta)
    elif direcao == "radial":
        gradiente_radial(canvas, paleta)
    else:
        raise ValueError(
            f"Direção '{direcao}' inválida. Use: horizontal, vertical ou radial"
        )

    return canvas


def gerar_gradiente_composto(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "ocean",
    semente: int | None = None,
) -> np.ndarray:
    """
    Gera um gradiente composto (horizontal + radial com blend).

    Cria um efeito visual mais interessante combinando dois gradientes.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.

    Returns:
        Canvas numpy array com gradiente composto.
    """
    if semente is not None:
        np.random.seed(semente)

    paleta = obter_paleta(paleta_nome)

    # Gradiente base horizontal
    canvas_h = criar_canvas(largura, altura)
    gradiente_horizontal(canvas_h, paleta)

    # Gradiente radial para sobreposição
    canvas_r = criar_canvas(largura, altura)
    gradiente_radial(canvas_r, paleta)

    # Blend dos dois (50/50)
    canvas = (canvas_h.astype(float) * 0.5 + canvas_r.astype(float) * 0.5).astype(np.uint8)

    return canvas
