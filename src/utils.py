"""
utils.py — Funções utilitárias para o projeto generative-py.
"""

import random
import numpy as np


def configurar_seed(semente: int | None = None) -> int:
    """
    Configura seeds para reprodutibilidade (random e numpy).

    Args:
        semente: Valor do seed. Se None, gera um aleatório.

    Returns:
        O seed utilizado.
    """
    if semente is None:
        semente = random.randint(0, 2**32 - 1)

    random.seed(semente)
    np.random.seed(semente)
    return semente


def normalizar(array: np.ndarray, min_saida: float = 0.0, max_saida: float = 1.0) -> np.ndarray:
    """
    Normaliza um array numpy para um intervalo especificado.

    Args:
        array: Array de entrada.
        min_saida: Valor mínimo de saída.
        max_saida: Valor máximo de saída.

    Returns:
        Array normalizado.
    """
    array_min = array.min()
    array_max = array.max()

    if array_max - array_min == 0:
        return np.full_like(array, (min_saida + max_saida) / 2)

    return min_saida + (array - array_min) / (array_max - array_min) * (max_saida - min_saida)


def limitar(array: np.ndarray, min_val: float = 0.0, max_val: float = 255.0) -> np.ndarray:
    """
    Limita os valores de um array a um intervalo.

    Args:
        array: Array de entrada.
        min_val: Valor mínimo.
        max_val: Valor máximo.

    Returns:
        Array com valores limitados.
    """
    return np.clip(array, min_val, max_val)
