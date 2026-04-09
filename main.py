#!/usr/bin/env python3
"""
generative-py — Arte Generativa com Python

Uso:
    python main.py gradiente --direcao horizontal --cores sunset
    python main.py fractal mandelbrot --cores ocean
    python main.py --help
"""

import typer
from pathlib import Path

from src.canvas import salvar_imagem
from src.palettes import listar_paletas, obter_paleta
from src.utils import configurar_seed
from src.gradientes import gerar_gradiente, gerar_gradiente_composto
from src.geometrico import (
    gerar_espiral,
    gerar_ondas,
    gerar_interferencia,
    gerar_circulos_concentricos,
    gerar_tesselacao,
)
from src.fractais import (
    gerar_mandelbrot,
    gerar_julia,
    gerar_sierpinski,
    gerar_arvore_fractal,
)
from src.flow_fields import (
    gerar_flow_field,
    gerar_campo_vetorial,
)
from src.animacao import (
    gerar_animacao_zoom_fractal,
    gerar_animacao_flow,
    gerar_animacao_morphing_cores,
)
from src.galeria import (
    gerar_grid_galeria,
    gerar_grid_multi_paleta,
)

app = typer.Typer(
    name="generative-py",
    help="🎨 Arte Generativa com Python — Sem IA, Apenas Matemática",
    add_completion=False,
)


def _validar_paleta(nome: str) -> str:
    """Valida se a paleta existe."""
    nome = nome.lower()
    disponiveis = listar_paletas()
    if nome not in disponiveis:
        raise typer.BadParameter(
            f"Paleta '{nome}' não encontrada. Disponíveis: {', '.join(disponiveis)}"
        )
    return nome


def _garantir_dir_saida(caminho: str) -> None:
    """Garante que o diretório do arquivo de saída existe."""
    dir_pai = Path(caminho).parent
    dir_pai.mkdir(parents=True, exist_ok=True)


@app.command()
def gradiente(
    direcao: str = typer.Argument(
        "horizontal",
        help="Direção do gradiente: horizontal, vertical, radial ou composto",
    ),
    largura: int = typer.Option(
        1920, "--largura", "-w", help="Largura da imagem em pixels"
    ),
    altura: int = typer.Option(
        1080, "--altura", "-h", help="Altura da imagem em pixels"
    ),
    cores: str = typer.Option(
        "sunset", "--cores", "-c", help="Paleta de cores (ex: sunset, ocean, neon)"
    ),
    semente: int | None = typer.Option(
        None, "--semente", "-s", help="Seed para reprodutibilidade"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída (ex: arte.png)"
    ),
):
    """
    Gera um gradiente artístico.

    Exemplos:
        python main.py gradiente horizontal --cores sunset
        python main.py gradiente radial --cores neon
        python main.py gradiente composto --cores aurora -s 42
    """
    cores_validada = _validar_paleta(cores)
    seed_usada = configurar_seed(semente)

    if saida is None:
        saida = f"gradiente_{direcao}_{cores_validada}_{seed_usada}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🎨 Gerando gradiente '{direcao}' com paleta '{cores_validada}'...")
    typer.echo(f"   Dimensões: {largura}x{altura} | Seed: {seed_usada}")

    if direcao == "composto":
        canvas = gerar_gradiente_composto(largura, altura, cores_validada, semente)
    else:
        canvas = gerar_gradiente(direcao, largura, altura, cores_validada, semente)

    salvar_imagem(canvas, saida)
    typer.echo(f"✅ Imagem salva em: {saida}")


@app.command()
def geometrico(
    tipo: str = typer.Argument(
        "espiral",
        help="Tipo: espiral, ondas, interferência, círculos, tesselacao",
    ),
    largura: int = typer.Option(
        1920, "--largura", "-w", help="Largura da imagem em pixels"
    ),
    altura: int = typer.Option(
        1080, "--altura", "-h", help="Altura da imagem em pixels"
    ),
    cores: str = typer.Option(
        "sunset", "--cores", "-c", help="Paleta de cores"
    ),
    semente: int | None = typer.Option(
        None, "--semente", "-s", help="Seed para reprodutibilidade"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída (ex: arte.png)"
    ),
):
    """
    Gera padrões geométricos.

    Tipos:
        espiral       — Espirais logarítmicas
        ondas         — Ondas seno/cosseno
        interferência — Padrão de interferência (moiré)
        círculos      — Círculos concêntricos
        tesselacao    — Tesselação (hexágonos ou triângulos)

    Exemplos:
        python main.py geometrico espiral --cores neon
        python main.py geometrico ondas --cores ocean -s 42
        python main.py geometrico tesselacao --cores dracula
    """
    cores_validada = _validar_paleta(cores)
    seed_usada = configurar_seed(semente)

    if saida is None:
        saida = f"geometrico_{tipo}_{cores_validada}_{seed_usada}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🎨 Gerando '{tipo}' com paleta '{cores_validada}'...")
    typer.echo(f"   Dimensões: {largura}x{altura} | Seed: {seed_usada}")

    if tipo == "espiral":
        canvas = gerar_espiral(largura, altura, cores_validada, semente)
    elif tipo == "ondas":
        canvas = gerar_ondas(largura, altura, cores_validada, semente)
    elif tipo in ("interferência", "interferencia"):
        canvas = gerar_interferencia(largura, altura, cores_validada, semente)
    elif tipo in ("círculos", "circulos"):
        canvas = gerar_circulos_concentricos(largura, altura, cores_validada, semente)
    elif tipo == "tesselacao":
        canvas = gerar_tesselacao(largura, altura, cores_validada, semente)
    else:
        typer.echo(
            f"❌ Tipo '{tipo}' inválido. Use: espiral, ondas, interferência, círculos, tesselacao"
        )
        raise typer.Exit(code=1)

    salvar_imagem(canvas, saida)
    typer.echo(f"✅ Imagem salva em: {saida}")


@app.command()
def fractal(
    tipo: str = typer.Argument(
        "mandelbrot",
        help="Tipo: mandelbrot, julia, sierpinski, arvore",
    ),
    largura: int = typer.Option(
        1920, "--largura", "-w", help="Largura da imagem em pixels"
    ),
    altura: int = typer.Option(
        1080, "--altura", "-h", help="Altura da imagem em pixels"
    ),
    cores: str = typer.Option(
        "sunset", "--cores", "-c", help="Paleta de cores"
    ),
    semente: int | None = typer.Option(
        None, "--semente", "-s", help="Seed para reprodutibilidade"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída (ex: arte.png)"
    ),
):
    """
    Gera fractais matemáticos.

    Tipos:
        mandelbrot  — Conjunto de Mandelbrot (clássico)
        julia       — Conjunto de Julia
        sierpinski  — Triângulo de Sierpinski (Chaos Game)
        arvore      — Árvore fractal recursiva

    Exemplos:
        python main.py fractal mandelbrot --cores sunset
        python main.py fractal julia --cores ocean -s 42
        python main.py fractal sierpinski --cores fire
        python main.py fractal arvore --cores aurora -s 99
    """
    cores_validada = _validar_paleta(cores)
    seed_usada = configurar_seed(semente)

    if saida is None:
        saida = f"fractal_{tipo}_{cores_validada}_{seed_usada}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🎨 Gerando fractal '{tipo}' com paleta '{cores_validada}'...")
    typer.echo(f"   Dimensões: {largura}x{altura} | Seed: {seed_usada}")

    if tipo == "mandelbrot":
        canvas = gerar_mandelbrot(largura, altura, cores_validada, semente)
    elif tipo == "julia":
        canvas = gerar_julia(largura, altura, cores_validada, semente)
    elif tipo == "sierpinski":
        canvas = gerar_sierpinski(largura, altura, cores_validada, semente)
    elif tipo == "arvore":
        canvas = gerar_arvore_fractal(largura, altura, cores_validada, semente)
    else:
        typer.echo(
            f"❌ Tipo '{tipo}' inválido. Use: mandelbrot, julia, sierpinski, arvore"
        )
        raise typer.Exit(code=1)

    salvar_imagem(canvas, saida)
    typer.echo(f"✅ Imagem salva em: {saida}")


@app.command()
def flow(
    tipo: str = typer.Argument(
        "rastros",
        help="Tipo: rastros, vento, vetorial",
    ),
    largura: int = typer.Option(
        1920, "--largura", "-w", help="Largura da imagem em pixels"
    ),
    altura: int = typer.Option(
        1080, "--altura", "-h", help="Altura da imagem em pixels"
    ),
    cores: str = typer.Option(
        "ocean", "--cores", "-c", help="Paleta de cores"
    ),
    semente: int | None = typer.Option(
        None, "--semente", "-s", help="Seed para reprodutibilidade"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída (ex: arte.png)"
    ),
):
    """
    Gera flow fields com partículas seguindo ruído Perlin.

    Tipos:
        rastros  — Partículas com rastros suaves (clássico)
        vento    — Padrão denso de vento/água
        vetorial — Campo vetorial com setas

    Exemplos:
        python main.py flow rastros --cores ocean -s 42
        python main.py flow vento --cores aurora -s 123
        python main.py flow vetorial --cores nord -s 7
    """
    cores_validada = _validar_paleta(cores)
    seed_usada = configurar_seed(semente)

    if saida is None:
        saida = f"flow_{tipo}_{cores_validada}_{seed_usada}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🎨 Gerando flow field '{tipo}' com paleta '{cores_validada}'...")
    typer.echo(f"   Dimensões: {largura}x{altura} | Seed: {seed_usada}")

    if tipo == "vetorial":
        canvas = gerar_campo_vetorial(largura, altura, cores_validada, semente)
    else:
        canvas = gerar_flow_field(
            largura, altura, cores_validada, semente,
            modo=tipo
        )

    salvar_imagem(canvas, saida)
    typer.echo(f"✅ Imagem salva em: {saida}")


@app.command()
def galeria(
    tipo: str = typer.Argument(
        "mandelbrot",
        help="Tipo de arte para o grid",
    ),
    cores: str = typer.Option(
        "sunset", "--cores", "-c", help="Paleta de cores"
    ),
    tamanho: int = typer.Option(
        400, "--tamanho", "-t", help="Tamanho de cada célula (px)"
    ),
    semente: int = typer.Option(
        0, "--semente", "-s", help="Seed inicial"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída"
    ),
):
    """
    Gera grid 3×3 de variações com seeds diferentes.

    Perfeito para criar posts no LinkedIn mostrando múltiplas
    variações do mesmo algoritmo.

    Exemplos:
        python main.py galeria mandelbrot --cores sunset
        python main.py galeria espiral --cores neon -s 10
        python main.py galeria flow --cores ocean
    """
    cores_validada = _validar_paleta(cores)

    if saida is None:
        saida = f"galeria_{tipo}_{cores_validada}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🖼️  Gerando grid 3×3 de '{tipo}' com paleta '{cores_validada}'...")

    gerar_grid_galeria(tipo, cores_validada, "", tamanho, 3, semente, saida)
    typer.echo(f"✅ Grid salvo em: {saida}")


@app.command()
def paletas_grid(
    tipo: str = typer.Argument(
        "mandelbrot",
        help="Tipo de arte",
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo de saída"
    ),
):
    """
    Gera grid comparando 9 paletas no mesmo algoritmo.

    Exemplos:
        python main.py paletas-grid mandelbrot
        python main.py paletas-grid espiral
    """
    if saida is None:
        saida = f"galeria_paletas_{tipo}.png"

    _garantir_dir_saida(saida)

    typer.echo(f"🎨 Gerando grid de paletas para '{tipo}'...")
    gerar_grid_multi_paleta(tipo, "", saida=saida)
    typer.echo(f"✅ Grid de paletas salvo em: {saida}")


@app.command()
def animacao(
    tipo: str = typer.Argument(
        "zoom",
        help="Tipo: zoom, flow, morphing",
    ),
    cores: str = typer.Option(
        "sunset", "--cores", "-c", help="Paleta de cores"
    ),
    frames: int = typer.Option(
        30, "--frames", "-f", help="Número de frames"
    ),
    semente: int | None = typer.Option(
        None, "--semente", "-s", help="Seed para reprodutibilidade"
    ),
    saida: str = typer.Option(
        None, "--saida", "-o", help="Arquivo GIF de saída"
    ),
):
    """
    Gera animação GIF.

    Tipos:
        zoom     — Zoom no fractal Mandelbrot
        flow     — Flow field evoluindo
        morphing — Transição entre paletas

    Exemplos:
        python main.py animacao zoom --cores sunset -f 30
        python main.py animacao flow --cores ocean -s 42
        python main.py animacao morphing
    """
    cores_validada = _validar_paleta(cores)

    if saida is None:
        saida = f"animacao_{tipo}.gif"

    _garantir_dir_saida(saida)

    typer.echo(f"🎬 Gerando animação '{tipo}'...")
    typer.echo(f"   Frames: {frames} | Seed: {semente}")

    if tipo == "zoom":
        gerar_animacao_zoom_fractal(saida, cores_validada, semente, num_frames=frames)
    elif tipo == "flow":
        gerar_animacao_flow(saida, cores_validada, semente, num_frames=frames)
    elif tipo == "morphing":
        gerar_animacao_morphing_cores(saida, semente, num_frames=frames)
    else:
        typer.echo(f"❌ Tipo '{tipo}' inválido. Use: zoom, flow, morphing")
        raise typer.Exit(code=1)

    typer.echo(f"✅ Animação salva em: {saida}")


@app.command()
def paletas():
    """Lista todas as paletas de cores disponíveis."""
    typer.echo("🎨 Paletas disponíveis:")
    typer.echo("")
    for nome in listar_paletas():
        cores = obter_paleta(nome)
        cor_exemplo = cores[0]
        typer.echo(f"  {nome:15s} — {len(cores)} cores (ex: RGB{cor_exemplo})")
    typer.echo("")
    typer.echo("Use com: python main.py gradiente --cores <nome>")


@app.command()
def info():
    """Exibe informações do projeto."""
    typer.echo("🎨 generative-py v0.1.0")
    typer.echo("")
    typer.echo("Arte Generativa com Python — Sem IA, Apenas Matemática")
    typer.echo("")
    typer.echo("Comandos disponíveis:")
    typer.echo("  gradiente    — Gera gradientes artísticos")
    typer.echo("  geometrico   — Gera padrões geométricos")
    typer.echo("  fractal      — Gera fractais")
    typer.echo("  flow         — Gera flow fields")
    typer.echo("  galeria      — Gera grid 3×3 de variações")
    typer.echo("  animacao     — Gera GIF animado")
    typer.echo("  paletas      — Lista paletas de cores")
    typer.echo("  info         — Esta mensagem")
    typer.echo("")
    typer.echo("Use: python main.py <comando> --help")


if __name__ == "__main__":
    app()
