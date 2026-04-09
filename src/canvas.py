"""
canvas.py — Criação e manipulação de canvas para arte generativa.

Fornece funções para criar imagens usando numpy + Pillow,
manipular pixels e salvar em PNG/JPG.
"""

from typing import Tuple
import numpy as np
from PIL import Image


def criar_canvas(
    largura: int = 1920,
    altura: int = 1080,
    cor_fundo: Tuple[int, int, int] = (0, 0, 0),
) -> np.ndarray:
    """
    Cria um canvas vazio com a cor de fundo especificada.

    Args:
        largura: Largura do canvas em pixels.
        altura: Altura do canvas em pixels.
        cor_fundo: Tupla RGB para a cor de fundo.

    Returns:
        Array numpy 3D (altura, largura, 3) uint8.
    """
    canvas = np.zeros((altura, largura, 3), dtype=np.uint8)
    canvas[:, :] = cor_fundo
    return canvas


def salvar_imagem(canvas: np.ndarray, caminho: str) -> str:
    """
    Salva o canvas como imagem (PNG ou JPG).

    Args:
        canvas: Array numpy 3D (altura, largura, 3) uint8.
        caminho: Caminho do arquivo de saída (ex: "arte.png").

    Returns:
        Caminho do arquivo salvo.
    """
    imagem = Image.fromarray(canvas, mode="RGB")
    imagem.save(caminho)
    return caminho


def pixel(canvas: np.ndarray, x: int, y: int, cor: Tuple[int, int, int]) -> None:
    """
    Define a cor de um pixel específico.

    Args:
        canvas: Array numpy a ser modificado (in-place).
        x: Coordenada X (coluna).
        y: Coordenada Y (linha).
        cor: Tupla RGB (0-255).
    """
    altura, largura = canvas.shape[:2]
    if 0 <= x < largura and 0 <= y < altura:
        canvas[y, x] = cor


def linha_horizontal(
    canvas: np.ndarray,
    y: int,
    cor: Tuple[int, int, int],
    x_inicio: int = 0,
    x_fim: int | None = None,
) -> None:
    """
    Desenha uma linha horizontal.

    Args:
        canvas: Array numpy a ser modificado.
        y: Coordenada Y da linha.
        cor: Tupla RGB.
        x_inicio: Coluna inicial.
        x_fim: Coluna final (default: largura total).
    """
    altura, largura = canvas.shape[:2]
    if x_fim is None:
        x_fim = largura
    x_inicio = max(0, x_inicio)
    x_fim = min(largura, x_fim)
    if 0 <= y < altura:
        canvas[y, x_inicio:x_fim] = cor


def linha_vertical(
    canvas: np.ndarray,
    x: int,
    cor: Tuple[int, int, int],
    y_inicio: int = 0,
    y_fim: int | None = None,
) -> None:
    """
    Desenha uma linha vertical.

    Args:
        canvas: Array numpy a ser modificado.
        x: Coordenada X da linha.
        cor: Tupla RGB.
        y_inicio: Linha inicial.
        y_fim: Linha final (default: altura total).
    """
    altura, largura = canvas.shape[:2]
    if y_fim is None:
        y_fim = altura
    y_inicio = max(0, y_inicio)
    y_fim = min(altura, y_fim)
    if 0 <= x < largura:
        canvas[y_inicio:y_fim, x] = cor


def circulo(
    canvas: np.ndarray,
    centro_x: int,
    centro_y: int,
    raio: int,
    cor: Tuple[int, int, int],
    preenchido: bool = False,
) -> None:
    """
    Desenha um círculo (cheio ou contorno).

    Args:
        canvas: Array numpy a ser modificado.
        centro_x: Coordenada X do centro.
        centro_y: Coordenada Y do centro.
        raio: Raio do círculo em pixels.
        cor: Tupla RGB.
        preenchido: Se True, preenche o círculo inteiro.
    """
    altura, largura = canvas.shape[:2]
    y, x = np.ogrid[:altura, :largura]
    distancia = np.sqrt((x - centro_x) ** 2 + (y - centro_y) ** 2)

    if preenchido:
        mascara = distancia <= raio
    else:
        mascara = np.abs(distancia - raio) <= 1.5

    canvas[mascara] = cor


def retangulo(
    canvas: np.ndarray,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    cor: Tuple[int, int, int],
    preenchido: bool = False,
) -> None:
    """
    Desenha um retângulo.

    Args:
        canvas: Array numpy a ser modificado.
        x1, y1: Canto superior esquerdo.
        x2, y2: Canto inferior direito.
        cor: Tupla RGB.
        preenchido: Se True, preenche o retângulo.
    """
    altura, largura = canvas.shape[:2]
    x1, x2 = max(0, x1), min(largura, x2)
    y1, y2 = max(0, y1), min(altura, y2)

    if preenchido:
        canvas[y1:y2, x1:x2] = cor
    else:
        canvas[y1, x1:x2] = cor          # topo
        canvas[y2 - 1, x1:x2] = cor      # base
        canvas[y1:y2, x1] = cor          # esquerda
        canvas[y1:y2, x2 - 1] = cor      # direita
