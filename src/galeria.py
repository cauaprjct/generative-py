"""
galeria.py — Geração de galeria (grid 3×3) com variações de seeds.

Cria imagens compiladas mostrando múltiplas variações de um mesmo
algoritmo com seeds diferentes, perfeito para posts no LinkedIn.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from src.canvas import criar_canvas
from src.palettes import obter_paleta, interpolar_cores, gradiente_radial


def gerar_grid_galeria(
    comando: str = "gradiente",
    paleta_nome: str = "sunset",
    direcao: str = "horizontal",
    tamanho: int = 400,
    grid: int = 3,
    semente_base: int = 0,
    saida: str = "galeria_preview.png",
) -> str:
    """
    Gera um grid N×N de variações com seeds diferentes.

    Args:
        comando: Tipo de arte (gradiente, geometrico, fractal, flow).
        paleta_nome: Nome da paleta de cores.
        direcao: Direção/tipo secundário.
        tamanho: Tamanho de cada célula do grid.
        grid: Tamanho do grid (3 = 3×3).
        semente_base: Seed inicial.
        saida: Caminho do arquivo de saída.

    Returns:
        Caminho do arquivo gerado.
    """
    total = grid * grid
    largura_total = tamanho * grid
    altura_total = tamanho * grid

    # Fundo escuro
    canvas_total = criar_canvas(largura_total, altura_total, (20, 20, 30))

    for i in range(total):
        row = i // grid
        col = i % grid
        seed = semente_base + i

        # Gerar imagem individual
        img = _gerar_imagem_tipo(comando, direcao, tamanho, tamanho, paleta_nome, seed)

        # Colocar no grid
        x = col * tamanho
        y = row * tamanho
        canvas_total[y:y + tamanho, x:x + tamanho] = img

        # Label com seed
        canvas_total = _adicionar_label(canvas_total, x, y, tamanho, f"seed={seed}")

    # Salvar
    imagem_final = Image.fromarray(canvas_total)
    imagem_final.save(saida)
    return saida


def _gerar_imagem_tipo(
    comando: str,
    direcao: str,
    largura: int,
    altura: int,
    paleta: str,
    seed: int,
) -> np.ndarray:
    """Gera uma imagem baseada no tipo de comando."""
    if comando == "gradiente":
        from src.gradientes import gerar_gradiente, gerar_gradiente_composto
        if direcao == "composto":
            return gerar_gradiente_composto(largura, altura, paleta, seed)
        return gerar_gradiente(direcao, largura, altura, paleta, seed)

    elif comando == "espiral":
        from src.geometrico import gerar_espiral
        return gerar_espiral(largura, altura, paleta, seed)

    elif comando == "ondas":
        from src.geometrico import gerar_ondas
        return gerar_ondas(largura, altura, paleta, seed)

    elif comando == "interferencia":
        from src.geometrico import gerar_interferencia
        return gerar_interferencia(largura, altura, paleta, seed)

    elif comando == "circulos":
        from src.geometrico import gerar_circulos_concentricos
        return gerar_circulos_concentricos(largura, altura, paleta, seed)

    elif comando == "tesselacao":
        from src.geometrico import gerar_tesselacao
        return gerar_tesselacao(largura, altura, paleta, seed)

    elif comando == "mandelbrot":
        from src.fractais import gerar_mandelbrot
        return gerar_mandelbrot(largura, altura, paleta, seed)

    elif comando == "julia":
        from src.fractais import gerar_julia
        return gerar_julia(largura, altura, paleta, seed)

    elif comando == "sierpinski":
        from src.fractais import gerar_sierpinski
        return gerar_sierpinski(largura, altura, paleta, seed, num_pontos=100000)

    elif comando == "arvore":
        from src.fractais import gerar_arvore_fractal
        return gerar_arvore_fractal(largura, altura, paleta, seed, profundidade_max=9)

    elif comando == "flow":
        from src.flow_fields import gerar_flow_field
        return gerar_flow_field(largura, altura, paleta, seed,
                                num_particulas=1000, passos=100)

    # Fallback: gradiente
    from src.gradientes import gerar_gradiente
    return gerar_gradiente("horizontal", largura, altura, paleta, seed)


def _adicionar_label(
    canvas: np.ndarray,
    x: int,
    y: int,
    tamanho: int,
    texto: str,
) -> np.ndarray:
    """Adiciona label no canto inferior esquerdo."""
    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    # Fundo semi-transparente para o texto
    label_h = 25
    draw.rectangle(
        [x, y + tamanho - label_h, x + tamanho, y + tamanho],
        fill=(0, 0, 0, 180),
    )

    # Texto
    try:
        font = ImageFont.load_default()
    except Exception:
        font = ImageFont.load_default()

    draw.text((x + 5, y + tamanho - label_h + 5), texto, fill=(255, 255, 255), font=font)

    return np.array(imagem_pil)


def gerar_grid_multi_paleta(
    comando: str = "mandelbrot",
    direcao: str = "",
    paletas: list | None = None,
    tamanho: int = 400,
    saida: str = "galeria_paletas.png",
) -> str:
    """
    Gera grid comparando múltiplas paletas no mesmo algoritmo.

    Args:
        comando: Tipo de arte.
        direcao: Direção/tipo secundário.
        paletas: Lista de nomes de paletas (default: 9 paletas).
        tamanho: Tamanho de cada célula.
        saida: Caminho de saída.

    Returns:
        Caminho do arquivo gerado.
    """
    if paletas is None:
        paletas = ["sunset", "ocean", "neon", "cyberpunk", "nord",
                   "dracula", "fire", "aurora", "golden"]

    grid = 3
    largura_total = tamanho * grid
    altura_total = tamanho * grid
    canvas_total = criar_canvas(largura_total, altura_total, (20, 20, 30))

    for i, paleta_nome in enumerate(paletas[:grid * grid]):
        row = i // grid
        col = i % grid
        seed = 42  # Seed fixa para comparação justa

        img = _gerar_imagem_tipo(comando, direcao, tamanho, tamanho, paleta_nome, seed)
        canvas_total[row * tamanho:(row + 1) * tamanho,
                    col * tamanho:(col + 1) * tamanho] = img

        canvas_total = _adicionar_label(canvas_total, col * tamanho, row * tamanho,
                                        tamanho, paleta_nome)

    imagem_final = Image.fromarray(canvas_total)
    imagem_final.save(saida)
    return saida
