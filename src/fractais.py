"""
fractais.py — Algoritmos de fractais para arte generativa (Fase 3).

Inclui: Mandelbrot, Julia, Sierpinski e árvore fractal recursiva.
"""

from typing import Tuple
import numpy as np

from src.canvas import criar_canvas
from src.palettes import obter_paleta, interpolar_cores
from src.utils import normalizar


def gerar_mandelbrot(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "sunset",
    semente: int | None = None,
    max_iter: int = 256,
    centro_x: float = -0.5,
    centro_y: float = 0.0,
    zoom: float = 1.0,
) -> np.ndarray:
    """
    Gera o conjunto de Mandelbrot com colorização suave.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        max_iter: Número máximo de iterações.
        centro_x: Centro X no plano complexo.
        centro_y: Centro Y no plano complexo.
        zoom: Fator de zoom (1.0 = visão padrão).

    Returns:
        Canvas numpy array com Mandelbrot renderizado.
    """
    if semente is not None:
        np.random.seed(semente)

    # Mapear pixels para o plano complexo
    x_min = centro_x - 2.0 / zoom
    x_max = centro_x + 2.0 / zoom
    y_min = centro_y - (2.0 * altura / largura) / zoom
    y_max = centro_y + (2.0 * altura / largura) / zoom

    # Criar grid complexo (vetorizado com numpy)
    x = np.linspace(x_min, x_max, largura)
    y = np.linspace(y_min, y_max, altura)
    c_real, c_imag = np.meshgrid(x, y)

    # Iteração de Mandelbrot com proteção contra overflow
    z_real = np.zeros_like(c_real, dtype=np.float64)
    z_imag = np.zeros_like(c_imag, dtype=np.float64)
    iteracoes = np.zeros((altura, largura), dtype=np.int32)
    divergiu_mascara = np.zeros((altura, largura), dtype=bool)

    for i in range(max_iter):
        # z = z² + c (apenas onde ainda não divergiu)
        ativo = ~divergiu_mascara

        z_real_ativo = z_real[ativo]
        z_imag_ativo = z_imag[ativo]

        z_real_novo = z_real_ativo ** 2 - z_imag_ativo ** 2 + c_real[ativo]
        z_imag_novo = 2 * z_real_ativo * z_imag_ativo + c_imag[ativo]

        z_real[ativo] = z_real_novo
        z_imag[ativo] = z_imag_novo

        # Verificar divergência
        novo_divergiu = (z_real ** 2 + z_imag ** 2) > 4
        acabou_de_divergir = novo_divergiu & ~divergiu_mascara
        iteracoes[acabou_de_divergir] = i
        divergiu_mascara |= novo_divergiu

        # Se todos divergiram, parar
        if divergiu_mascara.all():
            break

    # Colorização suave (smooth coloring)
    modulo_z = np.sqrt(z_real ** 2 + z_imag ** 2)
    modulo_z = np.clip(modulo_z, 1e-10, 1e100)  # evitar overflow

    # Fórmula de normalização suave
    log2_modulo = np.log2(modulo_z)
    log_log2 = np.log(np.clip(log2_modulo, 1e-10, None)) / np.log(2)
    suave = iteracoes.astype(float) + 1 - log_log2

    # Para pontos que divergiram imediatamente
    suave[iteracoes == 0] = 0

    # Normalizar para 0-255
    suave_norm = normalizar(suave, 0, 255)

    # Aplicar paleta
    paleta = obter_paleta(paleta_nome)
    cores = np.array(interpolar_cores(paleta, 256), dtype=np.uint8)

    indices = suave_norm.astype(np.uint8)
    canvas = cores[indices]

    # Fundo preto para pontos dentro do conjunto
    canvas[iteracoes == max_iter - 1] = (0, 0, 0)

    return canvas


def gerar_julia(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "ocean",
    semente: int | None = None,
    max_iter: int = 256,
    c_real: float = -0.7269,
    c_imag: float = 0.1889,
    zoom: float = 1.0,
) -> np.ndarray:
    """
    Gera o conjunto de Julia com parâmetros customizáveis.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        max_iter: Número máximo de iterações.
        c_real: Parte real da constante c.
        c_imag: Parte imaginária da constante c.
        zoom: Fator de zoom.

    Returns:
        Canvas numpy array com Julia renderizado.
    """
    if semente is not None:
        np.random.seed(semente)

    # Zona padrão: centrada na origem
    x_min = -2.0 / zoom
    x_max = 2.0 / zoom
    y_min = -2.0 * altura / largura / zoom
    y_max = 2.0 * altura / largura / zoom

    # Grid complexo
    x = np.linspace(x_min, x_max, largura)
    y = np.linspace(y_min, y_max, altura)
    z_real, z_imag = np.meshgrid(x, y)

    iteracoes = np.zeros((altura, largura), dtype=np.int32)
    divergiu_mascara = np.zeros((altura, largura), dtype=bool)

    for i in range(max_iter):
        ativo = ~divergiu_mascara

        z_real_ativo = z_real[ativo]
        z_imag_ativo = z_imag[ativo]

        z_real_novo = z_real_ativo ** 2 - z_imag_ativo ** 2 + c_real
        z_imag_novo = 2 * z_real_ativo * z_imag_ativo + c_imag

        z_real[ativo] = z_real_novo
        z_imag[ativo] = z_imag_novo

        novo_divergiu = (z_real ** 2 + z_imag ** 2) > 4
        acabou_de_divergir = novo_divergiu & ~divergiu_mascara
        iteracoes[acabou_de_divergir] = i
        divergiu_mascara |= novo_divergiu

        if divergiu_mascara.all():
            break

    # Colorização suave
    suave = iteracoes.astype(float)
    mascara_div = (z_real ** 2 + z_imag ** 2) > 1
    log_val = np.log(np.sqrt(z_real ** 2 + z_imag ** 2) + 1e-10) / np.log(2)
    suave[mascara_div] += 1 - np.log(log_val[mascara_div] + 1e-10) / np.log(2)

    suave_norm = normalizar(suave, 0, 255)

    # Aplicar paleta
    paleta = obter_paleta(paleta_nome)
    cores = np.array(interpolar_cores(paleta, 256), dtype=np.uint8)

    indices = suave_norm.astype(np.uint8)
    canvas = cores[indices]

    canvas[iteracoes == max_iter - 1] = (0, 0, 0)

    return canvas


def gerar_julia_aleatorio(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "neon",
    semente: int | None = None,
    max_iter: int = 256,
    zoom: float = 1.0,
) -> np.ndarray:
    """
    Gera um conjunto de Julia com parâmetros aleatórios interessantes.

    Seleciona automaticamente valores de c que geram visuais bonitos.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        max_iter: Número máximo de iterações.
        zoom: Fator de zoom.

    Returns:
        Canvas numpy array.
    """
    if semente is not None:
        np.random.seed(semente)

    # Valores de c conhecidos por gerar Julia bonitos
    julias_famosos = [
        (-0.7269, 0.1889),   # Clássico
        (-0.8, 0.156),        # Espiral duplo
        (0.285, 0.01),        # Dendrito fino
        (-0.4, 0.6),          # Forma orgânica
        (0.355, 0.355),       # Rosa complexa
        (-0.70176, -0.3842),  # Variação interessante
        (-0.1, 0.651),        # Forma assimétrica
    ]

    c = julias_famosos[np.random.randint(0, len(julias_famosos))]
    return gerar_julia(largura, altura, paleta_nome, semente, max_iter, c[0], c[1], zoom)


def gerar_sierpinski(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "fire",
    semente: int | None = None,
    num_pontos: int = 500000,
) -> np.ndarray:
    """
    Gera o triângulo de Sierpinski usando o jogo do caos (Chaos Game).

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        num_pontos: Número de pontos a plotar.

    Returns:
        Canvas numpy array com Sierpinski.
    """
    if semente is not None:
        np.random.seed(semente)

    canvas = criar_canvas(largura, altura, (5, 5, 10))

    # Vértices do triângulo equilátero
    margem = 100
    altura_tri = min(largura, altura) - 2 * margem
    centro_x = largura / 2
    centro_y = altura / 2

    v1 = (centro_x, centro_y - altura_tri / 2)
    v2 = (centro_x - altura_tri / 2, centro_y + altura_tri / 2)
    v3 = (centro_x + altura_tri / 2, centro_y + altura_tri / 2)
    vertices = [v1, v2, v3]

    # Paleta para colorização
    paleta = obter_paleta(paleta_nome)

    # Ponto inicial aleatório
    x, y = centro_x, centro_y

    # Contagem de visitas por pixel (para densidade)
    densidade = np.zeros((altura, largura), dtype=np.int32)

    # Chaos Game: iterar milhares de vezes
    for i in range(num_pontos):
        # Escolher vértice aleatório
        vertice = vertices[np.random.randint(0, 3)]

        # Mover para ponto médio
        x = (x + vertice[0]) / 2
        y = (y + vertice[1]) / 2

        # Registrar pixel
        px, py = int(x), int(y)
        if 0 <= px < largura and 0 <= py < altura:
            densidade[py, px] += 1

    # Normalizar densidade para cores
    densidade_norm = normalizar(np.log(densidade + 1), 0, 255)

    # Aplicar paleta
    cores = np.array(interpolar_cores(paleta, 256), dtype=np.uint8)
    indices = densidade_norm.astype(np.uint8)

    # Aplicar apenas onde há pontos
    mascara = densidade > 0
    canvas[mascara] = cores[indices[mascara]]

    return canvas


def gerar_arvore_fractal(
    largura: int = 1920,
    altura: int = 1080,
    paleta_nome: str = "aurora",
    semente: int | None = None,
    profundidade_max: int = 10,
    angulo_base: float = np.pi / 6,
    comprimento_base: float = 150.0,
    razao: float = 0.75,
) -> np.ndarray:
    """
    Gera uma árvore fractal recursiva.

    Args:
        largura: Largura do canvas.
        altura: Altura do canvas.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        profundidade_max: Profundidade máxima da recursão.
        angulo_base: Ângulo de bifurcação.
        comprimento_base: Comprimento do tronco.
        razao: Fator de redução a cada nível.

    Returns:
        Canvas numpy array com árvore fractal.
    """
    if semente is not None:
        np.random.seed(semente)

    from PIL import Image, ImageDraw

    canvas = criar_canvas(largura, altura, (10, 10, 15))
    imagem_pil = Image.fromarray(canvas)
    draw = ImageDraw.Draw(imagem_pil)

    paleta = obter_paleta(paleta_nome)
    cores = interpolar_cores(paleta, profundidade_max + 1)

    # Posição inicial: base central
    x_ini = largura / 2
    y_ini = altura - 50

    # Desenhar árvore recursivamente
    _desenhar_galho_pil(draw, x_ini, y_ini, -np.pi / 2, comprimento_base,
                        profundidade_max, profundidade_max, angulo_base, razao, cores,
                        largura, altura)

    return np.array(imagem_pil)


def _desenhar_galho_pil(
    draw,
    x: float,
    y: float,
    angulo: float,
    comprimento: float,
    profundidade_atual: int,
    profundidade_max: int,
    angulo_base: float,
    razao: float,
    cores: list,
    largura: int,
    altura: int,
) -> None:
    """
    Desenha um galho da árvore usando PIL (otimizado).
    """
    if profundidade_atual <= 0 or comprimento < 2:
        return

    # Calcular ponto final do galho
    x_fim = x + comprimento * np.cos(angulo)
    y_fim = y + comprimento * np.sin(angulo)

    # Cor baseada na profundidade
    cor = cores[min(profundidade_max - profundidade_atual, len(cores) - 1)]

    # Espessura baseada na profundidade
    espessura = max(1, profundidade_atual)

    # Desenhar linha do galho
    draw.line([(x, y), (x_fim, y_fim)], fill=cor, width=espessura)

    # Recursão: dois galhos filhos
    variacao_angulo = angulo_base * (0.8 + np.random.random() * 0.4)
    variacao_comp = razao * (0.9 + np.random.random() * 0.2)

    # Galho esquerdo
    _desenhar_galho_pil(draw, x_fim, y_fim,
                        angulo - variacao_angulo,
                        comprimento * variacao_comp,
                        profundidade_atual - 1,
                        profundidade_max, angulo_base, razao, cores,
                        largura, altura)

    # Galho direito
    _desenhar_galho_pil(draw, x_fim, y_fim,
                        angulo + variacao_angulo,
                        comprimento * variacao_comp,
                        profundidade_atual - 1,
                        profundidade_max, angulo_base, razao, cores,
                        largura, altura)

    # Às vezes, um galho central
    if profundidade_atual > 3 and np.random.random() < 0.3:
        _desenhar_galho_pil(draw, x_fim, y_fim,
                            angulo + np.random.uniform(-0.1, 0.1),
                            comprimento * variacao_comp * 0.8,
                            profundidade_atual - 1,
                            profundidade_max, angulo_base, razao, cores,
                            largura, altura)


def _desenhar_galho(
    canvas: np.ndarray,
    x: float,
    y: float,
    angulo: float,
    comprimento: float,
    profundidade_atual: int,
    profundidade_max: int,
    angulo_base: float,
    razao: float,
    cores: list,
) -> None:
    """
    Desenha um galho da árvore recursivamente.

    Args:
        canvas: Canvas numpy array.
        x, y: Posição inicial do galho.
        angulo: Ângulo do galho em radianos.
        comprimento: Comprimento do galho.
        profundidade_atual: Profundidade atual da recursão.
        profundidade_max: Profundidade máxima.
        angulo_base: Ângulo de bifurcação.
        razao: Fator de redução.
        cores: Lista de cores por profundidade.
    """
    if profundidade_atual <= 0 or comprimento < 2:
        return

    # Calcular ponto final do galho
    x_fim = x + comprimento * np.cos(angulo)
    y_fim = y + comprimento * np.sin(angulo)

    # Cor baseada na profundidade
    cor = cores[min(profundidade_max - profundidade_atual, len(cores) - 1)]

    # Espessura baseada na profundidade (mais grosso na base)
    espessura = max(1, profundidade_atual)

    # Desenhar linha do galho
    _desenhar_linha(canvas, x, y, x_fim, y_fim, cor, espessura)

    # Recursão: dois galhos filhos
    variacao_angulo = angulo_base * (0.8 + np.random.random() * 0.4)
    variacao_comp = razao * (0.9 + np.random.random() * 0.2)

    # Galho esquerdo
    _desenhar_galho(canvas, x_fim, y_fim,
                    angulo - variacao_angulo,
                    comprimento * variacao_comp,
                    profundidade_atual - 1,
                    profundidade_max, angulo_base, razao, cores)

    # Galho direito
    _desenhar_galho(canvas, x_fim, y_fim,
                    angulo + variacao_angulo,
                    comprimento * variacao_comp,
                    profundidade_atual - 1,
                    profundidade_max, angulo_base, razao, cores)

    # Às vezes, um galho central (para árvores mais naturais)
    if profundidade_atual > 3 and np.random.random() < 0.3:
        _desenhar_galho(canvas, x_fim, y_fim,
                        angulo + np.random.uniform(-0.1, 0.1),
                        comprimento * variacao_comp * 0.8,
                        profundidade_atual - 1,
                        profundidade_max, angulo_base, razao, cores)


def _desenhar_linha(
    canvas: np.ndarray,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    cor: Tuple[int, int, int],
    espessura: int = 1,
) -> None:
    """
    Desenha uma linha com espessura no canvas (algoritmo de Bresenhama).

    Args:
        canvas: Canvas numpy array.
        x1, y1: Ponto inicial.
        x2, y2: Ponto final.
        cor: Cor RGB.
        espessura: Espessura da linha.
    """
    altura, largura = canvas.shape[:2]

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    cx, cy = x1, y1

    while True:
        px, py = int(cx), int(cy)

        # Desenhar com espessura
        y_min = max(0, py - espessura // 2)
        y_max = min(altura, py + espessura // 2 + 1)
        x_min = max(0, px - espessura // 2)
        x_max = min(largura, px + espessura // 2 + 1)
        canvas[y_min:y_max, x_min:x_max] = cor

        if cx == x2 and cy == y2:
            break

        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            cx += sx
        if e2 < dx:
            err += dx
            cy += sy
