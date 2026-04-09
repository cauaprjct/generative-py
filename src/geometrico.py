"""
geometrico.py — Padrões geométricos para arte generativa (Fase 2).

Inclui: espirais, ondas, grade de interferência, círculos concêntricos
e tesselações (triângulos, hexágonos).
"""

from typing import List, Tuple
import numpy as np

from src.canvas import criar_canvas
from src.palettes import obter_paleta, interpolar_cores
from src.utils import normalizar


def gerar_espiral(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "sunset",
    semente: int | None = None,
    num_espirais: int = 3,
    densidade: float = 0.02,
    espessura: float = 1.5,
) -> np.ndarray:
    """
    Gera espirais logarítmicas sobre fundo escuro.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_espirais: Número de espirais sobrepostas.
        densidade: Quão apertada é a espiral.
        espessura: Espessura das linhas da espiral.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    canvas = criar_canvas(largura, altura, (5, 5, 10))
    paleta = obter_paleta(paleta_nome)
    cores = interpolar_cores(paleta, num_espirais)

    centro_x, centro_y = largura / 2, altura / 2

    for i in range(num_espirais):
        angulo_rotacao = (2 * np.pi / num_espirais) * i

        # Gerar pontos da espiral
        t = np.linspace(0, 12 * np.pi, 15000)
        r = np.exp(densidade * t)

        # Coordenadas
        x = r * np.cos(t + angulo_rotacao) + centro_x
        y = r * np.sin(t + angulo_rotacao) + centro_y

        # Filtrar pontos dentro do canvas
        mascara = (x >= 0) & (x < largura) & (y >= 0) & (y < altura)
        x, y = x[mascara], y[mascara]

        # Desenhar espiral com espessura
        cor = cores[i % len(cores)]
        for px, py in zip(x.astype(int), y.astype(int)):
            raio = max(1, int(espessura * (1 - py / altura) * 2))
            y_min = max(0, py - raio)
            y_max = min(altura, py + raio + 1)
            x_min = max(0, px - raio)
            x_max = min(largura, px + raio + 1)
            canvas[y_min:y_max, x_min:x_max] = cor

    return canvas


def gerar_ondas(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "ocean",
    semente: int | None = None,
    num_ondas: int = 5,
    amplitude: float = 50.0,
    frequencia: float = 0.02,
) -> np.ndarray:
    """
    Gera padrão de ondas usando seno/cosseno.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_ondas: Número de ondas sobrepostas.
        amplitude: Altura máxima das ondas.
        frequencia: Frequência das ondas.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    y, x = np.mgrid[0:altura, 0:largura]

    # Criar ondas sobrepostas
    onda_total = np.zeros((altura, largura), dtype=float)

    for i in range(num_ondas):
        fase = np.random.uniform(0, 2 * np.pi)
        freq_x = frequencia * np.random.uniform(0.8, 1.2)
        freq_y = frequencia * np.random.uniform(0.8, 1.2)
        amp = amplitude / (i + 1)

        onda_total += amp * np.sin(x * freq_x + fase) * np.cos(y * freq_y + fase)

    # Normalizar para 0-255
    onda_normalizada = normalizar(onda_total, 0, 255)

    # Aplicar paleta
    paleta = obter_paleta(paleta_nome)
    cores = np.array(interpolar_cores(paleta, 256), dtype=np.uint8)

    indices = onda_normalizada.astype(np.uint8)
    canvas = cores[indices]

    return canvas


def gerar_interferencia(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "neon",
    semente: int | None = None,
    num_fontes: int = 4,
) -> np.ndarray:
    """
    Gera grade de cores com padrão de interferência (moiré).

    Múltiplas fontes emitem ondas circulares que interferem entre si.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_fontes: Número de fontes de onda.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    # Posicionar fontes aleatoriamente
    fontes_x = np.random.uniform(0, largura, num_fontes)
    fontes_y = np.random.uniform(0, altura, num_fontes)
    frequencias = np.random.uniform(0.03, 0.08, num_fontes)

    y, x = np.mgrid[0:altura, 0:largura]

    # Calcular interferência
    interferencia = np.zeros((altura, largura), dtype=float)

    for fx, fy, freq in zip(fontes_x, fontes_y, frequencias):
        distancia = np.sqrt((x - fx) ** 2 + (y - fy) ** 2)
        interferencia += np.sin(distancia * freq)

    # Normalizar
    interferencia_norm = normalizar(interferencia, 0, 255)

    # Aplicar paleta
    paleta = obter_paleta(paleta_nome)
    cores = np.array(interpolar_cores(paleta, 256), dtype=np.uint8)

    indices = interferencia_norm.astype(np.uint8)
    canvas = cores[indices]

    return canvas


def gerar_circulos_concentricos(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "golden",
    semente: int | None = None,
    num_circulos: int = 30,
    modo: str = "anéis",
) -> np.ndarray:
    """
    Gera círculos concêntricos com cores dinâmicas.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_circulos: Número de círculos.
        modo: "anéis" (contorno) ou "cheio" (preenchido alternando).

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    canvas = criar_canvas(largura, altura, (10, 10, 15))
    paleta = obter_paleta(paleta_nome)
    cores = interpolar_cores(paleta, num_circulos)

    centro_x, centro_y = largura / 2, altura / 2
    raio_max = min(largura, altura) / 2
    raios = np.linspace(raio_max, 0, num_circulos)

    for i, raio in enumerate(raios):
        cor = cores[i % len(cores)]

        if modo == "cheio":
            y, x = np.ogrid[:altura, :largura]
            distancia = np.sqrt((x - centro_x) ** 2 + (y - centro_y) ** 2)
            mascara = distancia <= raio
            canvas[mascara] = cor
        else:
            # Modo anéis (contorno)
            y, x = np.ogrid[:altura, :largura]
            distancia = np.sqrt((x - centro_x) ** 2 + (y - centro_y) ** 2)
            espessura = max(2, raio_max / num_circulos * 0.4)
            mascara = np.abs(distancia - raio) <= espessura
            canvas[mascara] = cor

    return canvas


def gerar_tesselacao(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "cyberpunk",
    semente: int | None = None,
    forma: str = "hexágono",
    tamanho: int = 60,
) -> np.ndarray:
    """
    Gera tesselação (triângulos ou hexágonos).

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        forma: "hexágono" ou "triângulo".
        tamanho: Tamanho de cada célula.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    canvas = criar_canvas(largura, altura, (15, 15, 20))
    paleta = obter_paleta(paleta_nome)

    if forma == "hexágono":
        canvas = _tesselacao_hexagono(canvas, largura, altura, paleta, tamanho)
    elif forma == "triângulo":
        canvas = _tesselacao_triangulo(canvas, largura, altura, paleta, tamanho)
    else:
        raise ValueError(f"Forma '{forma}' inválida. Use: hexágono ou triângulo")

    return canvas


def _tesselacao_hexagono(
    canvas: np.ndarray,
    largura: int,
    altura: int,
    paleta: List[Tuple[int, int, int]],
    tamanho: int,
) -> np.ndarray:
    """Desenha tesselação de hexágonos (otimizado com PIL)."""
    from PIL import Image, ImageDraw

    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    # Dimensões do hexágono
    hex_w = tamanho * 2
    hex_h = np.sqrt(3) * tamanho

    y_pos = 0
    row = 0

    while y_pos < altura + hex_h:
        x_offset = (hex_w * 0.75) if row % 2 else 0
        x_pos = -x_offset

        while x_pos < largura + hex_w:
            # Escolher cor da paleta com variação
            cor_idx = (row * 7 + int(x_pos / hex_w) * 3) % len(paleta)
            cor_base = paleta[cor_idx]

            # Variação sutil na cor
            variacao = np.random.randint(-20, 20, 3)
            cor = tuple(
                max(0, min(255, int(c + v))) for c, v in zip(cor_base, variacao)
            )

            # Gerar vértices do hexágono
            angulos = np.linspace(0, 2 * np.pi, 7)[:-1]
            vertices = [
                (int(x_pos + tamanho * np.cos(a)), int(y_pos + tamanho * np.sin(a)))
                for a in angulos
            ]

            draw.polygon(vertices, fill=cor)

            x_pos += hex_w * 1.5
        y_pos += hex_h
        row += 1

    return np.array(imagem_pil)


def _tesselacao_triangulo(
    canvas: np.ndarray,
    largura: int,
    altura: int,
    paleta: List[Tuple[int, int, int]],
    tamanho: int,
) -> np.ndarray:
    """Desenha tesselação de triângulos equiláteros (otimizado com PIL)."""
    from PIL import Image, ImageDraw

    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    tri_h = tamanho * np.sqrt(3) / 2
    num_tri_w = int(largura / tamanho) + 2
    num_tri_h = int(altura / tri_h) + 2

    for row in range(num_tri_h):
        for col in range(num_tri_w):
            x_base = col * tamanho - tamanho
            y_base = row * tri_h

            # Triângulo apontando pra cima ou pra baixo
            if (row + col) % 2 == 0:
                pts = [
                    (x_base, y_base + tri_h),
                    (x_base + tamanho, y_base + tri_h),
                    (x_base + tamanho / 2, y_base),
                ]
            else:
                pts = [
                    (x_base, y_base),
                    (x_base + tamanho, y_base),
                    (x_base + tamanho / 2, y_base + tri_h),
                ]

            # Cor com variação
            cor_idx = (row * 5 + col * 3) % len(paleta)
            cor_base = paleta[cor_idx]
            variacao = np.random.randint(-25, 25, 3)
            cor = tuple(
                max(0, min(255, int(c + v))) for c, v in zip(cor_base, variacao)
            )

            draw.polygon(pts, fill=cor)

    return np.array(imagem_pil)


def _ponto_dentro_poligono(
    px: np.ndarray, py: np.ndarray,
    vx: np.ndarray, vy: np.ndarray,
) -> np.ndarray:
    """
    Verifica se pontos estão dentro de um polígono (ray casting).

    Args:
        px, py: Coordenadas dos pontos (arrays 2D).
        vx, vy: Coordenadas dos vértices do polígono (arrays 1D).

    Returns:
        Array booleano indicando quais pontos estão dentro.
    """
    dentro = np.zeros_like(px, dtype=bool)
    n = len(vx) - 1  # último vértice é duplicado

    j = n - 1
    for i in range(n):
        mascara_y = ((py >= vy[i]) != (py >= vy[j]))

        if np.any(mascara_y):
            intersecao_x = vx[i] + (py - vy[i]) / (vy[j] - vy[i]) * (vx[j] - vx[i])
            dentro_y = mascara_y & (px < intersecao_x)
            dentro ^= dentro_y

        j = i

    return dentro
