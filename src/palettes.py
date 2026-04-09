"""
palettes.py — Paletas de cores pré-configuradas para arte generativa.

Cada paleta é uma lista de cores em hexadecimal, organizada em
ordem de transição (do escuro para o claro, ou por tema).
"""

from typing import List, Tuple
import numpy as np


# Paletas em formato hexadecimal
PALETTES_HEX: dict[str, List[str]] = {
    "sunset": [
        "#FF6B35", "#F7931E", "#FFD23F", "#E84393", "#6C5CE7",
    ],
    "ocean": [
        "#0A1628", "#1B3A5C", "#2E86AB", "#A8DADC", "#F1FAEE",
    ],
    "neon": [
        "#FF006E", "#39FF14", "#00F5FF", "#FF00FF", "#FFE600",
    ],
    "cyberpunk": [
        "#FCEE0A", "#9D00FF", "#00D4FF", "#FF003C", "#0A1128",
    ],
    "nord": [
        "#2E3440", "#3B4252", "#434C5E", "#88C0D0", "#8FBCBB",
        "#A3BE8C", "#EBCB8B", "#D08770", "#BF616A", "#B48EAD",
    ],
    "dracula": [
        "#282A36", "#44475A", "#6272A4", "#8BE9FD", "#50FA7B",
        "#FFB86C", "#FF79C6", "#BD93F9", "#FF5555", "#F1FA8C",
    ],
    "monochrome": [
        "#000000", "#333333", "#666666", "#999999", "#CCCCCC", "#FFFFFF",
    ],
    "fire": [
        "#000000", "#8B0000", "#FF4500", "#FF8C00", "#FFD700", "#FFFFF0",
    ],
    "aurora": [
        "#0F2027", "#203A43", "#2C5364", "#00FF87", "#A855F7",
        "#EC4899", "#60A5FA",
    ],
    "golden": [
        "#1C0F06", "#3D2314", "#6B3A2A", "#C8956C", "#F0D5A0", "#FFF8E7",
    ],
}


def hex_para_rgb(hex_cor: str) -> Tuple[int, int, int]:
    """
    Converte cor hexadecimal para tupla RGB.

    Args:
        hex_cor: Cor em formato hex (ex: "#FF6B35").

    Returns:
        Tupla (R, G, B) com valores 0-255.
    """
    hex_cor = hex_cor.lstrip("#")
    return tuple(int(hex_cor[i:i+2], 16) for i in (0, 2, 4))


def rgb_para_hex(r: int, g: int, b: int) -> str:
    """
    Converte tupla RGB para formato hexadecimal.

    Args:
        r, g, b: Valores 0-255.

    Returns:
        String hex (ex: "#FF6B35").
    """
    return f"#{r:02X}{g:02X}{b:02X}"


def obter_paleta(nome: str) -> List[Tuple[int, int, int]]:
    """
    Retorna uma paleta como lista de tuplas RGB.

    Args:
        nome: Nome da paleta (ex: "sunset").

    Returns:
        Lista de tuplas (R, G, B).

    Raises:
        ValueError: Se a paleta não existir.
    """
    nome = nome.lower()
    if nome not in PALETTES_HEX:
        disponiveis = ", ".join(PALETTES_HEX.keys())
        raise ValueError(
            f"Paleta '{nome}' não encontrada. Disponíveis: {disponiveis}"
        )
    return [hex_para_rgb(cor) for cor in PALETTES_HEX[nome]]


def listar_paletas() -> List[str]:
    """Retorna lista com nomes de todas as paletas disponíveis."""
    return list(PALETTES_HEX.keys())


def interpolar_cores(
    paleta: List[Tuple[int, int, int]],
    passos: int,
) -> List[Tuple[int, int, int]]:
    """
    Interpola linearmente entre todas as cores da paleta.

    Cria um gradiente suave passando por cada cor da paleta em ordem.

    Args:
        paleta: Lista de tuplas RGB.
        passos: Número total de cores interpoladas.

    Returns:
        Lista de tuplas RGB interpoladas (exatamente `passos` cores).
    """
    if len(paleta) < 2:
        return list(paleta) * passos

    paleta_array = np.array(paleta, dtype=float)

    # Criar pontos de controle equally spaced
    pontos_controle = np.linspace(0, 1, len(paleta))

    # Gerar pontos de interpolação
    pontos_interp = np.linspace(0, 1, passos)

    # Interpolar cada canal separadamente
    cores_interp = []
    for canal in range(3):
        valores = paleta_array[:, canal]
        interpolado = np.interp(pontos_interp, pontos_controle, valores)
        cores_interp.append(interpolado)

    # Combinar canais
    cores = []
    for i in range(passos):
        cor = (
            int(round(cores_interp[0][i])),
            int(round(cores_interp[1][i])),
            int(round(cores_interp[2][i])),
        )
        cores.append(cor)

    return cores


def gradiente_horizontal(
    canvas: np.ndarray,
    paleta: List[Tuple[int, int, int]],
) -> None:
    """
    Preenche o canvas com gradiente horizontal.

    Args:
        canvas: Array numpy a ser modificado.
        paleta: Lista de tuplas RGB.
    """
    altura, largura = canvas.shape[:2]
    cores = interpolar_cores(paleta, largura)

    for x in range(largura):
        canvas[:, x] = cores[x]


def gradiente_vertical(
    canvas: np.ndarray,
    paleta: List[Tuple[int, int, int]],
) -> None:
    """
    Preenche o canvas com gradiente vertical.

    Args:
        canvas: Array numpy a ser modificado.
        paleta: Lista de tuplas RGB.
    """
    altura, largura = canvas.shape[:2]
    cores = interpolar_cores(paleta, altura)

    for y in range(altura):
        canvas[y, :] = cores[y]


def gradiente_radial(
    canvas: np.ndarray,
    paleta: List[Tuple[int, int, int]],
    centro_x: float | None = None,
    centro_y: float | None = None,
) -> None:
    """
    Preenche o canvas com gradiente radial a partir do centro.

    Args:
        canvas: Array numpy a ser modificado.
        paleta: Lista de tuplas RGB.
        centro_x: X do centro (default: centro do canvas).
        centro_y: Y do centro (default: centro do canvas).
    """
    altura, largura = canvas.shape[:2]

    if centro_x is None:
        centro_x = largura / 2
    if centro_y is None:
        centro_y = altura / 2

    # Matriz de distâncias do centro
    y, x = np.ogrid[:altura, :largura]
    distancia = np.sqrt((x - centro_x) ** 2 + (y - centro_y) ** 2)
    distancia_max = np.sqrt(centro_x ** 2 + centro_y ** 2)
    distancia_normalizada = distancia / distancia_max

    # Interpolar cores (sempre 256 para mapeamento direto)
    num_cores = 256
    cores = np.array(interpolar_cores(paleta, num_cores), dtype=np.uint8)

    # Mapear distâncias para índices de cores
    indices = (distancia_normalizada * (num_cores - 1)).clip(0, num_cores - 1).astype(np.uint8)
    canvas[:] = cores[indices]
