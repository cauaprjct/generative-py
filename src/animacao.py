"""
animacao.py — Geração de GIFs e animações para arte generativa (Fase 5).

Usa imageio ou Pillow para criar animações a partir de frames gerados
por algoritmos de arte generativa.
"""

import os
import tempfile
from typing import Callable
import numpy as np
from PIL import Image

from src.palettes import obter_paleta, interpolar_cores
from src.canvas import criar_canvas
from src.fractais import gerar_mandelbrot
from src.flow_fields import gerar_ruido_perlin


def gerar_animacao_zoom_fractal(
    saida: str = "animacao.gif",
    paleta_nome: str = "sunset",
    semente: int | None = None,
    largura: int = 800,
    altura: int = 600,
    num_frames: int = 30,
    fps: int = 10,
) -> str:
    """
    Gera animação de zoom no conjunto de Mandelbrot.

    Args:
        saida: Caminho do arquivo GIF de saída.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        largura: Largura de cada frame.
        altura: Altura de cada frame.
        num_frames: Número de frames.
        fps: Frames por segundo.

    Returns:
        Caminho do arquivo GIF gerado.
    """
    if semente is not None:
        np.random.seed(semente)

    frames = []

    # Zoom exponencial
    zooms = np.logspace(1, 2.5, num_frames)

    for i, zoom in enumerate(zooms):
        print(f"  Frame {i + 1}/{num_frames} (zoom={zoom:.1f}x)...")

        frame = gerar_mandelbrot(
            largura, altura, paleta_nome, semente,
            max_iter=min(256, 100 + i * 10),
            zoom=zoom
        )
        frames.append(Image.fromarray(frame))

    # Salvar GIF
    frames[0].save(
        saida,
        save_all=True,
        append_images=frames[1:],
        duration=1000 // fps,
        loop=0,
        optimize=True,
    )

    return saida


def gerar_animacao_flow(
    saida: str = "flow_animado.gif",
    paleta_nome: str = "ocean",
    semente: int | None = None,
    largura: int = 800,
    altura: int = 600,
    num_frames: int = 40,
    fps: int = 12,
) -> str:
    """
    Gera animação de flow field evoluindo com o tempo.

    O ruído Perlin muda gradualmente criando efeito de fluido.

    Args:
        saida: Caminho do arquivo GIF de saída.
        paleta_nome: Nome da paleta de cores.
        semente: Seed para reprodutibilidade.
        largura: Largura de cada frame.
        altura: Altura de cada frame.
        num_frames: Número de frames.
        fps: Frames por segundo.

    Returns:
        Caminho do arquivo GIF gerado.
    """
    if semente is not None:
        np.random.seed(semente)

    from PIL import ImageDraw
    from src.flow_fields import gerar_ruido_perlin

    frames = []
    paleta = obter_paleta(paleta_nome)

    # Gerar campo base
    ruido_base = gerar_ruido_perlin(largura, altura, 0.005, semente, octavas=4)

    for i in range(num_frames):
        print(f"  Frame {i + 1}/{num_frames}...")

        # Variação temporal do ruído
        ruido_temporal = gerar_ruido_perlin(
            largura, altura, 0.005,
            semente + i if semente else i,
            octavas=4
        )

        # Blend dos ruídos
        peso = i / num_frames
        ruido = ruido_base * (1 - peso) + ruido_temporal * peso
        angulos = ruido * np.pi * 4

        # Desenhar frame
        canvas = criar_canvas(largura, altura, (5, 5, 10))
        imagem_pil = Image.fromarray(canvas)
        draw = ImageDraw.Draw(imagem_pil)

        # Partículas
        rng = np.random.RandomState(semente + i if semente else i)
        num_particulas = 2000

        for _ in range(num_particulas):
            x = rng.uniform(0, largura)
            y = rng.uniform(0, altura)
            cor = paleta[rng.randint(0, len(paleta))]

            pontos = [(int(x), int(y))]
            for _ in range(50):
                px, py = int(x), int(y)
                if 0 <= px < largura and 0 <= py < altura:
                    angulo = angulos[py, px]
                else:
                    break
                x += np.cos(angulo) * 2
                y += np.sin(angulo) * 2
                if 0 <= x < largura and 0 <= y < altura:
                    pontos.append((int(x), int(y)))
                else:
                    break

            if len(pontos) > 1:
                cor_suave = tuple(int(c * 0.6) for c in cor)
                draw.line(pontos, fill=cor_suave, width=1)

        frames.append(np.array(imagem_pil))

    # Converter para PIL e salvar
    pil_frames = [Image.fromarray(f) for f in frames]
    pil_frames[0].save(
        saida,
        save_all=True,
        append_images=pil_frames[1:],
        duration=1000 // fps,
        loop=0,
        optimize=True,
    )

    return saida


def gerar_animacao_morphing_cores(
    saida: str = "morphing.gif",
    semente: int | None = None,
    largura: int = 800,
    altura: int = 600,
    num_frames: int = 60,
    fps: int = 15,
) -> str:
    """
    Gera animação de morphing entre paletas de cores.

    Um gradiente radial transiciona suavemente entre paletas.

    Args:
        saida: Caminho do arquivo GIF de saída.
        semente: Seed para reprodutibilidade.
        largura: Largura de cada frame.
        altura: Altura de cada frame.
        num_frames: Número de frames.
        fps: Frames por segundo.

    Returns:
        Caminho do arquivo GIF gerado.
    """
    if semente is not None:
        np.random.seed(semente)

    from src.palettes import gradiente_radial

    paletas_nomes = ["sunset", "ocean", "neon", "aurora", "fire", "golden"]
    frames = []

    for i in range(num_frames):
        print(f"  Frame {i + 1}/{num_frames}...")

        # Interpolar entre duas paletas adjacentes
        idx1 = (i * len(paletas_nomes)) // num_frames
        idx2 = (idx1 + 1) % len(paletas_nomes)
        peso = ((i * len(paletas_nomes)) % num_frames) / num_frames

        paleta1 = obter_paleta(paletas_nomes[idx1])
        paleta2 = obter_paleta(paletas_nomes[idx2])

        # Blend das paletas
        paleta_blend = []
        for c1, c2 in zip(paleta1, paleta2):
            cor_blend = tuple(
                int(c1[j] * (1 - peso) + c2[j] * peso)
                for j in range(3)
            )
            paleta_blend.append(cor_blend)

        # Gerar frame
        canvas = criar_canvas(largura, altura, (10, 10, 15))
        gradiente_radial(canvas, paleta_blend)

        frames.append(Image.fromarray(canvas))

    # Salvar GIF
    frames[0].save(
        saida,
        save_all=True,
        append_images=frames[1:],
        duration=1000 // fps,
        loop=0,
        optimize=True,
    )

    return saida
