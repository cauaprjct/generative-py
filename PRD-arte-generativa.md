# PRD - generative-py

> **Arte Generativa com Python — Sem IA, Apenas Matemática**

---

## Objetivo

Criar um projeto Python de arte generativa que gere imagens visualmente impressionantes (fractais, mandalas, padrões geométricos, flow fields) usando algoritmos matemáticos, sem depender de IA generativa. O projeto deve ser visualmente impactante o suficiente para viralizar no LinkedIn, com código limpo, CLI profissional e galeria automática de variações.

---

## Nome do Projeto

### `generative-py`

**Justificativa**: Simples, direto e descritivo. Facilmente encontrável no GitHub e Google. Comunica imediatamente o propósito do projeto.

#### Nomes considerados (alternativas)

| Nome | Prós | Contras |
|------|------|---------|
| ~~no-ai-art~~ | Provocativo pro LinkedIn | Pode soar como "anti-IA" |
| ~~fractal-forge~~ | Marcante | Limita só a fractais |
| ~~python-canvas~~ | Genérico demais | Não diz "arte generativa" |
| ~~math-art-py~~ | Descritivo | Menos profissional |
| **generative-py** | ✅ Claro, profissional, buscável | — |

---

## Conceito de Arte Generativa

Arte generativa é arte criada por algoritmos que seguem regras matemáticas. O código define padrões, regras e aleatoriedade controlada para criar imagens únicas e complexas.

### Tipos de Arte Generativa

| Tipo | Descrição | Exemplos |
|------|-----------|----------|
| **Fractais** | Padrões que se repetem em escalas diferentes | Mandelbrot, Julia, Sierpinski |
| **Geometria** | Formas geométricas com regras | Espirais, polígonos, tesselações |
| **Flow Fields** | Partículas seguindo campos vetoriais | Ondas, fluídos, vento |
| **Turtle Graphics** | Desenho com "tartaruga" | Curvas de Koch, árvores, L-systems |
| **Noise Art** | Padrões baseados em ruído Perlin/Simplex | Montanhas, nuvens, texturas |

---

## Stack Tecnológica

### MVP (Obrigatório)

```
numpy         -> Cálculos matemáticos e arrays vetorizados
Pillow        -> Gerar e salvar imagens (PNG/JPG)
typer[all]    -> CLI profissional com autocompletion
```

### Opcionais (Faseados por Complexidade)

```
# Performance em Flow Fields
noise         -> Ruído Perlin clássico (puro Python)
perlin-numpy  -> Alternativa vetorizada com numpy (mais rápida)

# Arte Generativa Avançada
generativepy  -> Biblioteca feita por Martin McBride (pycairo + numpy + Pillow)
                  Facilita criação de imagens, sequências e GIFs
                  Módulo de cores pronto, exemplos excelentes

# Animações
imageio       -> Criação de GIFs e vídeos (melhor que Pillow puro)
                Suporte a loops, otimização de frames

# Avançado (para evoluções futuras)
pygame        -> Animações em tempo real e interatividade
pycairo       -> Vetores de alta qualidade (SVG/PDF)
manim         -> Animações matemáticas (estilo 3Blue1Brown)
p5py (py5)    -> Versão Python do Processing (flow fields, partículas interativas)
```

### Por que manter o MVP leve?

- **Performance**: numpy + Pillow gera imagens 1920x1080 em < 10s
- **Simplicidade**: 3 dependências = fácil instalação (`pip install -r requirements.txt`)
- **Portabilidade**: Funciona em Windows, Mac e Linux sem dependências nativas complexas
- **Acessibilidade**: Qualquer pessoa consegue rodar sem configurar engines gráficas

---

## Melhorias Opcionais Baseadas em Pesquisa 2026

> Pesquisa realizada em Janeiro/2026 (GitHub, artigos, Reddit r/generative, etc.)

### 🔍 O que mudou em 2025/2026

| Descoberta | Impacto no Projeto | Prioridade |
|------------|-------------------|------------|
| **generativepy** (martinmcbride/generativepy) | Biblioteca madura para generative art. Usa pycairo + numpy + Pillow. Tem módulo de cores, exemplos prontos, suporta GIFs e vetores. | 🟡 Opcional avançado |
| **p5py (py5)** | Porta Python do Processing. Perfeita para flow fields, partículas e animações interativas. Comunidade ativa. | 🟡 Opcional avançado |
| **perlin-numpy** | Implementação pura numpy de ruído Perlin. 5-10x mais rápida que o pacote `noise`. Ideal para flow fields em alta resolução. | 🟢 Recomendado para Fase 4 |
| **imageio** | Biblioteca padrão para criar GIFs/vídeos. API simples, melhor otimização que Pillow puro. | 🟢 Recomendado para Fase 5 |

### 📊 Decisão de Stack

```
MVP (Fases 1-3):     numpy + Pillow + typer[all]
Flow Fields (Fase 4): + perlin-numpy (ou noise)
Animações (Fase 5):   + imageio
Avançado (Futuro):    generativepy, p5py, pycairo, manim
```

---

## Roteiro de Implementação

### Fase 1: Fundamentos (Base)

**Objetivo**: Entender como pixels funcionam em Python

- [x] Criar canvas em branco com Pillow
- [x] Manipular pixels individualmente (RGB/RGBA)
- [x] Salvar imagem gerada
- [x] Gerar gradiente simples (horizontal, vertical, radial)
- [x] Criar `palettes.py` com paletas prontas (ver seção dedicada)

### Fase 2: Padrões Geométricos

**Objetivo**: Criar padrões visuais impressionantes

- [x] Espiral logarítmica
- [x] Padrão de ondas (seno/cosseno)
- [x] Grade de cores com interferência
- [x] Círculos concêntricos com cores dinâmicas
- [x] Tesselações (triângulos, hexágonos)

### Fase 3: Fractais

**Objetivo**: O "uau" do projeto

- [x] Conjunto de Mandelbrot (clássico)
- [x] Conjunto de Julia (variação)
- [x] Triângulo de Sierpinski
- [x] Árvore fractal recursiva

### Fase 4: Flow Fields (Diferencial)

**Objetivo**: Algo que pareça "vivo"

- [x] Partículas seguindo ruído Perlin
- [x] Padrão de vento/água
- [x] Rastros de partículas com cores
- [x] **Performance**: Ruído Perlin vetorizado puro numpy (sem dependência externa)

### Fase 5: Empacotamento

**Objetivo**: Tornar o projeto compartilhável

- [x] CLI completa com `typer` (9 comandos)
- [x] Geração automática de galeria (grid 3×3 de variações com seeds diferentes)
- [x] README com exemplos visuais (20+ imagens)
- [x] Animação GIF (zoom fractal, flow field, morphing de cores)
- [x] Grid de preview gerado automaticamente com `galeria`
- [x] Grid comparativo de paletas (`paletas-grid`)

---

## Paletas de Cores (`palettes.py`)

### Paletas Obrigatórias

| Nome | Cores | Inspiração |
|------|-------|------------|
| `sunset` | Laranja → Rosa → Roxo | Pôr do sol |
| `ocean` | Azul escuro → Ciano → Branco | Profundidade do mar |
| `neon` | Rosa → Verde-limão → Ciano | Cyberpunk/Retrowave |
| `cyberpunk` | Amarelo → Roxo → Azul elétrico | Blade Runner |
| `nord` | Azul acinzentado → Aurora | Tema Nord (popular em dev tools) |
| `dracula` | Roxo → Verde → Rosa | Tema Dracula |
| `monochrome` | Preto → Cinza → Branco | Minimalista |
| `fire` | Preto → Vermelho → Amarelo → Branco | Chamas |
| `aurora` | Verde → Roxo → Rosa → Azul | Aurora boreal |
| `golden` | Marrom escuro → Dourado → Branco | Luxo/elegância |

### Formato das Paletas

```python
PALETTES = {
    "sunset": ["#FF6B35", "#F7931E", "#FFD23F", "#E84393", "#6C5CE7"],
    "ocean":  ["#0A1628", "#1B3A5C", "#2E86AB", "#A8DADC", "#F1FAEE"],
    # ... etc
}
```

---

## Entradas (CLI)

| Parâmetro | Flag | Tipo | Descrição | Exemplo |
|-----------|------|------|-----------|---------|
| `tipo` | posicional | string | Tipo de arte | `fractal`, `geometrico`, `flow` |
| `--largura` | `-w` | int | Largura da imagem | `1920` |
| `--altura` | `-h` | int | Altura da imagem | `1080` |
| `--cores` | `-c` | string | Paleta de cores | `sunset`, `ocean`, `neon` |
| `--semente` | `-s` | int | Seed para reprodutibilidade | `42` |
| `--saida` | `-o` | string | Arquivo de saída | `arte.png` |
| `--galeria` | `-g` | flag | Gerar grid 3×3 de variações | `--galeria` |
| `--animacao` | `-a` | flag | Gerar GIF animado | `--animacao` |

### Exemplos de Uso

```bash
# Fractal Mandelbrot com paleta sunset
python main.py fractal --cores sunset --largura 1920 --altura 1080

# Geométrico com seed específica
python main.py geometrico --semente 123 --cores neon

# Gerar galeria 3×3 (9 variações)
python main.py flow --galeria --cores aurora

# Gerar GIF animado
python main.py flow --animacao --cores ocean
```

---

## Saídas

| Arquivo | Formato | Descrição |
|---------|---------|-----------|
| `arte.png` | PNG | Imagem gerada em alta resolução |
| `galeria/` | pasta | Grid 3×3 de variações (com seeds diferentes) |
| `galeria_preview.png` | PNG | Grid compilado de todas as variações |
| `animacao.gif` | GIF | Versão animada (se aplicável) |

---

## Restrições Técnicas

- Usar apenas bibliotecas leves no MVP (numpy + Pillow + typer)
- Gerar imagem em no máximo 10 segundos (para 1920x1080)
- Suportar sementes (seeds) para reprodutibilidade
- Código deve ser limpo, comentado e tipado (type hints)
- Funcionar em Windows, Mac e Linux
- CLI deve ter `--help` descritivo e autocompletion
- Paletas devem ser extensíveis (fácil adicionar novas)

---

## Critérios de Aprovação

1. ✅ Gera pelo menos 5 tipos diferentes de arte generativa
2. ✅ Imagens são visualmente impressionantes (qualidade de post de LinkedIn)
3. ✅ CLI funcional com `typer` (com `--help`, flags e validação)
4. ✅ Código documentado e organizado com type hints
5. ✅ README com exemplos visuais (grid 3×3 gerado automaticamente)
6. ✅ Animação GIF de pelo menos 1 tipo de arte
7. ✅ Performance aceitável (< 10s por imagem em 1920x1080)
8. ✅ Pelo menos 10 paletas de cores pré-configuradas
9. ✅ Grid de preview gerado automaticamente com `--galeria`
10. ✅ Projeto instalável com `pip install -r requirements.txt`

---

## Estrutura do Projeto

```
generative-py/
├── main.py                 # CLI principal (typer)
├── requirements.txt        # Dependências do MVP
├── requirements-advanced.txt  # Dependências opcionais
├── README.md               # Documentação com grid de exemplos
├── galeria/                # Imagens geradas (exemplos)
├── galeria_preview.png     # Grid 3×3 automático
├── animacao.gif            # Demo animada
├── LICENSE                 # MIT License
└── src/
    ├── __init__.py
    ├── canvas.py           # Criação e manipulação de canvas
    ├── palettes.py         # Paletas de cores pré-configuradas
    ├── fractais.py         # Algoritmos de fractais
    ├── geometrico.py       # Padrões geométricos
    ├── flow_fields.py      # Flow fields e partículas
    ├── animacao.py         # Geração de GIFs (imageio)
    └── utils.py            # Funções utilitárias (seeds, validação)
```

---

## Estratégia de Publicação no LinkedIn

### Post Principal

```
🎨 "Meu código Python criou isso... sem IA!"

Sim, você não leu errado. Essas imagens foram 100%
geradas por algoritmos matemáticos escritos em Python.

Sem Stable Diffusion, sem Midjourney, sem DALL-E.
Apenas matemática + código.

O nome disso é ARTE GENERATIVA.

E o mais legal? O código é open source! 🚀

[Incluir 4-6 imagens geradas + grid 3×3]

#Python #ArteGenerativa #Programação #OpenSource #Coding
```

### Post Secundário (Engajamento)

```
🧵 Fio: Como criei arte generativa com Python em 7 dias

Dia 1: Entendi como pixels funcionam
Dia 2: Criei meu primeiro gradiente
Dia 3: Fractais me deixaram de queixo caído
Dia 4: Partículas seguindo ruído Perlin
Dia 5: Criei minha primeira animação
...

Tutorial completo no GitHub: [link]

#LearnInPublic #Python #Tutorial
```

### Grid Automático para LinkedIn

- Usar flag `--galeria` para gerar 9 variações (seeds diferentes)
- Compilar em grid 3×3 automaticamente
- Usar como imagem principal do post (impacto visual máximo)

### Post com Vídeo

- Gravar tela gerando arte em tempo real
- Mostrar o código junto com o resultado
- Usar ferramentas como OBS Studio ou Loom

---

## Referências de Inspiração

| Projeto | Autor | Descrição |
|---------|-------|-----------|
| The Book of Shaders | Patricio Gonzalez | Tutorial de shaders |
| Nature of Code | Daniel Shiffman | Simulações naturais |
| Generative Art | Matt Pearson | Livro referência |
| generativepy | Martin McBide | Biblioteca Python para generative art |
| Processing.org | - | Framework de arte generativa |
| Tyler Hobbs | - | Artista generativo famoso (Fidenza) |
| p5py (py5) | - | Python port do Processing |

---

## Roadmap de Evolução

```
Fase 1 (Semana 1): ✅ Canvas + Padrões simples + Paletas
Fase 2 (Semana 2): ✅ Fractais (Mandelbrot, Julia)
Fase 3 (Semana 3): ✅ Geométrico avançado (tesselações, espirais)
Fase 4 (Semana 4): ✅ Flow Fields + Partículas (Perlin puro numpy)
Fase 5 (Semana 5): ✅ Animações + CLI + Grid 3×3 + README
Fase 6 (Futuro):   generativepy, p5py, vetores SVG
```

---

## Checklist Final

- [x] Especificação aprovada
- [x] Nome do projeto definido: `generative-py`
- [x] Stack definida (MVP + opcionais)
- [x] Pesquisa 2026 incorporada
- [x] Paletas de cores especificadas
- [x] Roteiro de implementação claro
- [x] Estratégia de publicação definida
- [x] Grid automático 3×3 planejado
- [x] Fase 1 implementada e testada 🚀
- [x] Fase 2 implementada e testada 🚀
- [x] Fase 3 implementada e testada 🚀
- [x] Fase 4 implementada e testada 🚀
- [x] Fase 5 implementada e testada 🚀
- [x] **PROJETO 100% CONCLUÍDO** 🎉
