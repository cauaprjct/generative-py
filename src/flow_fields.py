"""
flow_fields.py — Flow fields e partículas para arte generativa (Fase 4).

Inclui: ruído Perlin vetorizado, flow fields clássicos, padrão de vento/água
e rastros de partículas com cores.
"""

from typing import Tuple
import numpy as np

from src.canvas import criar_canvas
from src.palettes import obter_paleta, interpolar_cores


# ============================================================
# Ruído Perlin Vetorizado (implementação pura numpy)
# ============================================================

def _gradiente_perlin(d: int, p: int, q: int) -> np.ndarray:
    """Vetores de gradiente para Perlin noise."""
    if d == 2:
        return np.array([[1, 1], [-1, 1], [1, -1], [-1, -1],
                         [1, 0], [-1, 0], [0, 1], [0, -1]])[p % 8] * q
    return np.zeros(2)


def _fade(t: np.ndarray) -> np.ndarray:
    """Curva de suavização 6t⁵ - 15t⁴ + 10t³."""
    return t * t * t * (t * (t * 6 - 15) + 10)


def _lerp(t: np.ndarray, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Interpolação linear."""
    return a + t * (b - a)


def _dot(grad: np.ndarray, diff: np.ndarray) -> np.ndarray:
    """Produto escalar entre gradiente e diferença."""
    return grad[..., 0] * diff[..., 0] + grad[..., 1] * diff[..., 1]


def gerar_ruido_perlin(
    largura: int = 1920,
    altura: int = 1080,
    escala: float = 0.01,
    semente: int | None = None,
    octavas: int = 4,
    persistencia: float = 0.5,
    lacunaridade: float = 2.0,
) -> np.ndarray:
    """
    Gera ruído Perlin 2D vetorizado com múltiplas oitavas.

    Args:
        largura: Largura do grid de ruído.
        altura: Altura do grid de ruído.
        escala: Fator de escala do ruído.
        semente: Seed para reprodutibilidade.
        octavas: Número de oitavas (detalhes).
        persistencia: Amplitude de cada oitava.
        lacunaridade: Frequência de cada oitava.

    Returns:
        Array numpy 2D com valores de ruído (-1 a 1).
    """
    if semente is not None:
        rng = np.random.RandomState(semente)
    else:
        rng = np.random.RandomState()

    # Gerar tabela de permutação
    perm = rng.permutation(256)
    perm = np.concatenate([perm, perm])

    # Gradientes pré-computados
    angulos = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    gradientes = np.array([[np.cos(a), np.sin(a)] for a in angulos])

    y, x = np.mgrid[0:altura, 0:largura]
    x_scaled = x * escala
    y_scaled = y * escala

    ruido_total = np.zeros((altura, largura), dtype=float)
    amplitude = 1.0
    frequencia = 1.0
    amplitude_max = 0.0

    for _ in range(octavas):
        # Coordenadas escaladas
        xi = (x_scaled * frequencia).astype(int) & 255
        yi = (y_scaled * frequencia).astype(int) & 255

        # Frações
        xf = (x_scaled * frequencia) - np.floor(x_scaled * frequencia)
        yf = (y_scaled * frequencia) - np.floor(y_scaled * frequencia)

        # Vetores de gradiente aleatórios
        gi00 = gradientes[perm[perm[xi] + yi] % 8]
        gi10 = gradientes[perm[perm[xi + 1] + yi] % 8]
        gi01 = gradientes[perm[perm[xi] + yi + 1] % 8]
        gi11 = gradientes[perm[perm[xi + 1] + yi + 1] % 8]

        # Produtos escalares
        d00 = _dot(gi00, np.stack([xf, yf], axis=-1))
        d10 = _dot(gi10, np.stack([xf - 1, yf], axis=-1))
        d01 = _dot(gi01, np.stack([xf, yf - 1], axis=-1))
        d11 = _dot(gi11, np.stack([xf - 1, yf - 1], axis=-1))

        # Suavização
        u = _fade(xf)
        v = _fade(yf)

        # Interpolação
        x0 = _lerp(u, d00, d10)
        x1 = _lerp(u, d01, d11)
        valor = _lerp(v, x0, x1)

        ruido_total += valor * amplitude
        amplitude_max += amplitude
        amplitude *= persistencia
        frequencia *= lacunaridade

    return ruido_total / amplitude_max


# ============================================================
# Flow Fields
# ============================================================

def gerar_flow_field(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "ocean",
    semente: int | None = None,
    num_particulas: int = 5000,
    passos: int = 300,
    escala_ruido: float = 0.005,
    octavas: int = 4,
    opacidade: float = 0.02,
    modo: str = "rastros",
) -> np.ndarray:
    """
    Gera flow field com partículas seguindo ruído Perlin.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_particulas: Número de partículas.
        passos: Número de passos por partícula.
        escala_ruido: Escala do ruído Perlin.
        octavas: Número de oitavas do ruído.
        opacidade: Opacidade de cada traço (0.01-0.1 recomendado).
        modo: "rastros" (transparente) ou "setas" (campo vetorial).

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        rng = np.random.RandomState(semente)
        np.random.seed(semente)
    else:
        rng = np.random.RandomState()

    canvas = criar_canvas(largura, altura, (5, 5, 10))

    # Gerar campo de ruído Perlin
    ruido = gerar_ruido_perlin(largura, altura, escala_ruido, semente, octavas)

    # Converter ruído em ângulos (campo vetorial)
    angulos = ruido * np.pi * 4  # multiplicar para mais variação

    # Posições iniciais aleatórias
    posicoes_x = rng.uniform(0, largura, num_particulas).astype(float)
    posicoes_y = rng.uniform(0, altura, num_particulas).astype(float)

    # Paleta de cores
    paleta = obter_paleta(paleta_nome)

    if modo == "rastros":
        canvas = _desenhar_rastros(
            canvas, posicoes_x, posicoes_y, angulos,
            largura, altura, num_particulas, passos, paleta, opacidade, rng
        )
    elif modo == "vento":
        canvas = _desenhar_vento(
            canvas, posicoes_x, posicoes_y, angulos,
            largura, altura, num_particulas, passos, paleta, rng
        )
    else:
        canvas = _desenhar_rastros(
            canvas, posicoes_x, posicoes_y, angulos,
            largura, altura, num_particulas, passos, paleta, opacidade, rng
        )

    return canvas


def _desenhar_rastros(
    canvas: np.ndarray,
    posicoes_x: np.ndarray,
    posicoes_y: np.ndarray,
    angulos: np.ndarray,
    largura: int,
    altura: int,
    num_particulas: int,
    passos: int,
    paleta: list,
    opacidade: float,
    rng: np.random.RandomState,
) -> np.ndarray:
    """Desenha rastros suaves de partículas."""
    from PIL import Image, ImageDraw

    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    for i in range(num_particulas):
        x, y = posicoes_x[i], posicoes_y[i]
        cor_idx = i % len(paleta)
        cor = paleta[cor_idx]

        # Desenhar trilha
        pontos = [(int(x), int(y))]
        for _ in range(passos):
            px, py = int(x), int(y)
            if 0 <= px < largura and 0 <= py < altura:
                angulo = angulos[py, px]
            else:
                break

            # Mover na direção do campo
            x += np.cos(angulo) * 2
            y += np.sin(angulo) * 2

            if 0 <= x < largura and 0 <= y < altura:
                pontos.append((int(x), int(y)))
            else:
                break

        # Desenhar linha com opacidade (simulada com cor mais escura)
        if len(pontos) > 1:
            cor_suave = tuple(int(c * 0.7) for c in cor)
            draw.line(pontos, fill=cor_suave, width=1)

    # Blend com canvas original
    canvas_blend = np.array(imagem_pil)
    canvas = (canvas.astype(float) * (1 - opacidade * 10) +
              canvas_blend.astype(float) * opacidade * 10).astype(np.uint8)
    canvas = np.clip(canvas, 0, 255)

    return canvas


def _desenhar_vento(
    canvas: np.ndarray,
    posicoes_x: np.ndarray,
    posicoes_y: np.ndarray,
    angulos: np.ndarray,
    largura: int,
    altura: int,
    num_particulas: int,
    passos: int,
    paleta: list,
    rng: np.random.RandomState,
) -> np.ndarray:
    """Desenha padrão de vento/água com partículas densas."""
    from PIL import Image, ImageDraw

    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    # Mais partículas, mais curtas
    for i in range(num_particulas * 2):
        x = rng.uniform(0, largura)
        y = rng.uniform(0, altura)
        cor_idx = i % len(paleta)
        cor = paleta[cor_idx]

        passos_local = rng.randint(50, 150)
        pontos = [(int(x), int(y))]

        for _ in range(passos_local):
            px, py = int(x), int(y)
            if 0 <= px < largura and 0 <= py < altura:
                angulo = angulos[py, px]
            else:
                break

            x += np.cos(angulo) * 1.5
            y += np.sin(angulo) * 1.5

            if 0 <= x < largura and 0 <= y < altura:
                pontos.append((int(x), int(y)))
            else:
                break

        if len(pontos) > 1:
            # Variação na cor
            variacao = rng.randint(-30, 30, 3)
            cor_var = tuple(max(0, min(255, c + v)) for c, v in zip(cor, variacao))
            draw.line(pontos, fill=cor_var, width=1)

    return np.array(imagem_pil)


# ============================================================
# Campo Vetorial Visual
# ============================================================

def gerar_campo_vetorial(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "nord",
    semente: int | None = None,
    escala_ruido: float = 0.02,
    tamanho_grade: int = 40,
) -> np.ndarray:
    """
    Gera visualização de campo vetorial com setas.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        escala_ruido: Escala do ruído Perlin.
        tamanho_grade: Espaçamento entre setas.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    from PIL import Image, ImageDraw

    canvas = criar_canvas(largura, altura, (15, 15, 20))
    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    # Gerar ruído
    ruido = gerar_ruido_perlin(largura, altura, escala_ruido, semente)
    angulos = ruido * np.pi * 4

    paleta = obter_paleta(paleta_nome)

    # Desenhar setas em grade
    for y in range(0, altura, tamanho_grade):
        for x in range(0, largura, tamanho_grade):
            angulo = angulos[y, x]
            magnitude = abs(ruido[y, x])

            # Cor baseada na magnitude
            cor_idx = int(magnitude * (len(paleta) - 1))
            cor = paleta[min(cor_idx, len(paleta) - 1)]

            # Desenhar linha na direção do campo
            comprimento = tamanho_grade * 0.4 * (0.5 + magnitude)
            x_fim = x + comprimento * np.cos(angulo)
            y_fim = y + comprimento * np.sin(angulo)

            draw.line([(x, y), (x_fim, y_fim)], fill=cor, width=2)

            # Pequena seta na ponta
            seta_len = 5
            angulo_seta1 = angulo + np.pi * 0.8
            angulo_seta2 = angulo - np.pi * 0.8

            draw.line([
                (x_fim, y_fim),
                (x_fim + seta_len * np.cos(angulo_seta1),
                 y_fim + seta_len * np.sin(angulo_seta1))
            ], fill=cor, width=1)

            draw.line([
                (x_fim, y_fim),
                (x_fim + seta_len * np.cos(angulo_seta2),
                 y_fim + seta_len * np.sin(angulo_seta2))
            ], fill=cor, width=1)

    return np.array(imagem_pil)
