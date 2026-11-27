#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Héctor Vega <mxhectorvega@gmail.com>
"""Genera el banner del perfil de GitHub.

La identidad no es un logo: es el propio entorno. La paleta sale del
`foot.ini` del autor (su terminal), que es la definición literal de su
identidad visual:

    background #0f0f0f   foreground #dddddd   black   #263640
    red        #d12f2c   green      #819400   yellow  #b08500
    blue       #2587cc   magenta    #696ebf   cyan    #289c93
    white      #bfbaac                        acento  #576ba5

La composición es una ventana de terminal a la izquierda y un panel de
especificaciones a la derecha: el lenguaje visual del propio autor.

Salida: assets/banner-oscuro.svg y assets/banner-claro.svg
"""

from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ASSETS = RAIZ / "assets"

ANCHO, ALTO = 1280, 340

# --- paleta, tomada del foot.ini del autor ---
BG = "#0f0f0f"
BG2 = "#15181c"
BARRA = "#1b1f24"
TEXTO = "#dddddd"
DIM = "#78838f"
AZUL = "#2587cc"
VIOLETA = "#576ba5"
CIAN = "#289c93"
AMARILLO = "#b08500"
VERDE = "#819400"
ROJO = "#d12f2c"

# --- variante clara (mismos acentos, fondo invertido) ---
L_BG = "#f4f5f7"
L_BG2 = "#e9ecf0"
L_BARRA = "#dfe3e9"
L_TEXTO = "#16181c"
L_DIM = "#5b6672"

MONO = "SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
FUENTE = "Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif"

USUARIO = "hector"
HOST = "vega"

#: (etiqueta, valor, color) del panel de especificaciones.
#: Todo verificado en los repositorios públicos del autor.
SPECS = [
    ("os",     "Arch Linux",                    AZUL),
    ("wm",     "Hyprland · bspwm · sway",       CIAN),
    ("shell",  "zsh",                           VERDE),
    ("term",   "foot · alacritty · kitty",      AMARILLO),
    ("stack",  "suckless · C · Python",         "#9aa0e0"),
    ("home",   "self-hosted",                   ROJO),
]

#: Líneas que se escriben dentro de la terminal.
TERMINAL = [
    ("prompt", "whoami"),
    ("salida", "Héctor Vega", TEXTO),
    ("prompt", "cat ~/intereses"),
    ("salida", "linux · dotfiles · suckless · homelab · streaming", DIM),
]


def _specs(x: float, y: float, ancho: float, alto: float, oscuro: bool) -> str:
    """Panel derecho: las especificaciones, en monoespaciada."""
    dim = DIM if oscuro else L_DIM
    texto = TEXTO if oscuro else L_TEXTO
    relleno = "#101418" if oscuro else "#ffffff"
    borde = "#23282e" if oscuro else "#d3d9e0"
    filas = []
    for i, (etiqueta, valor, color) in enumerate(SPECS):
        fy = y + 52 + i * 25
        filas.append(
            f'<text x="{x + 22}" y="{fy}" fill="{color}" font-size="13" '
            f'font-family="{MONO}" letter-spacing="0.4">{etiqueta}</text>'
            f'<text x="{x + 92}" y="{fy}" fill="{texto}" font-size="13" '
            f'font-family="{MONO}" letter-spacing="0.2">{valor}</text>')
    return f'''
  <g>
    <rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="9"
          fill="{relleno}" stroke="{borde}" stroke-width="1"/>
    <circle cx="{x + 22}" cy="{y + 22}" r="3.5" fill="{AZUL}"/>
    <text x="{x + 36}" y="{y + 27}" fill="{dim}" font-size="11.5"
          font-family="{MONO}" letter-spacing="1.8">SPECS</text>
    <line x1="{x + 22}" y1="{y + 38}" x2="{x + ancho - 22}" y2="{y + 38}"
          stroke="{borde}" stroke-width="1"/>
    {"".join(filas)}
  </g>'''


def _terminal(x: float, y: float, ancho: float, alto: float, oscuro: bool) -> str:
    """Ventana de terminal con la barra de título y el prompt."""
    barra = BARRA if oscuro else L_BARRA
    relleno = BG2 if oscuro else L_BG2
    texto = TEXTO if oscuro else L_TEXTO
    dim = DIM if oscuro else L_DIM
    borde = "#23282e" if oscuro else "#d3d9e0"

    lineas = []
    fy = y + 96
    for item in TERMINAL:
        if item[0] == "prompt":
            lineas.append(
                f'<text x="{x + 28}" y="{fy}" font-size="14.5" '
                f'font-family="{MONO}">'
                f'<tspan fill="{VERDE}">{USUARIO}@{HOST}</tspan>'
                f'<tspan fill="{dim}"> ~ $ </tspan>'
                f'<tspan fill="{texto}">{item[1]}</tspan></text>')
        else:
            lineas.append(
                f'<text x="{x + 28}" y="{fy}" fill="{item[2]}" font-size="14.5" '
                f'font-family="{MONO}">{item[1]}</text>')
        fy += 30

    # prompt final con el cursor, como en un terminal real
    lineas.append(
        f'<text x="{x + 28}" y="{fy}" font-size="14.5" font-family="{MONO}">'
        f'<tspan fill="{VERDE}">{USUARIO}@{HOST}</tspan>'
        f'<tspan fill="{dim}"> ~ $ </tspan></text>')
    lineas.append(f'<rect x="{x + 82}" y="{fy - 13}" width="9" height="17" '
                  f'fill="{AZUL}" opacity="0.8"/>')

    return f'''
  <g>
    <rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="10"
          fill="{relleno}" stroke="{borde}" stroke-width="1"/>
    <path d="M{x} {y + 10} a10 10 0 0 1 10 -10 h{ancho - 20} a10 10 0 0 1 10 10
             v26 h-{ancho} z" fill="{barra}"/>
    <line x1="{x}" y1="{y + 36}" x2="{x + ancho}" y2="{y + 36}"
          stroke="{borde}" stroke-width="1"/>
    <circle cx="{x + 24}" cy="{y + 18}" r="5.5" fill="{ROJO}"/>
    <circle cx="{x + 44}" cy="{y + 18}" r="5.5" fill="{AMARILLO}"/>
    <circle cx="{x + 64}" cy="{y + 18}" r="5.5" fill="{VERDE}"/>
    <text x="{x + ancho / 2}" y="{y + 23}" fill="{dim}" font-size="12"
          text-anchor="middle" font-family="{MONO}"
          letter-spacing="0.8">{USUARIO}@{HOST}: ~</text>
    {"".join(lineas)}
  </g>'''


def banner(oscuro: bool) -> str:
    fondo = BG if oscuro else L_BG
    dim = DIM if oscuro else L_DIM
    nombre = TEXTO if oscuro else L_TEXTO

    # geometría
    term_x, term_y = 40, 46
    term_ancho, term_alto = 800, 248
    pan_ancho, pan_alto = 348, 248
    pan_x = ANCHO - 40 - pan_ancho
    pan_y = term_y

    # el nombre va sobre la terminal, en el encabezado del banner
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}"
     width="{ANCHO}" height="{ALTO}" role="img"
     aria-label="Héctor Vega — mxhectorvega: Linux, dotfiles, homelab">
  <defs>
    <linearGradient id="fondo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{fondo}"/>
      <stop offset="60%" stop-color="{BG2 if oscuro else L_BG2}"/>
      <stop offset="100%" stop-color="{fondo}"/>
    </linearGradient>
    <radialGradient id="glow" cx="18%" cy="8%" r="70%">
      <stop offset="0%" stop-color="{AZUL}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{AZUL}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="{ANCHO}" height="{ALTO}" rx="14" fill="url(#fondo)"/>
  <rect width="{ANCHO}" height="{ALTO}" rx="14" fill="url(#glow)"/>

  <!-- identidad -->
  <text x="40" y="30" fill="{nombre}" font-size="17" font-weight="700"
        font-family="{FUENTE}" letter-spacing="0.4">mxhectorvega</text>
  <text x="{ANCHO - 40}" y="30" fill="{dim}" font-size="12.5"
        text-anchor="end" font-family="{MONO}"
        letter-spacing="1.6">veracruz · méxico</text>

  {_terminal(term_x, term_y, term_ancho, term_alto, oscuro)}
  {_specs(pan_x, pan_y, pan_ancho, pan_alto, oscuro)}

  <text x="40" y="{ALTO - 16}" fill="{dim}" font-size="12"
        font-family="{MONO}" letter-spacing="0.6">Infraestructura, redes y
    sistemas · Veracruz, México</text>
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for nombre, oscuro in (("banner-oscuro.svg", True), ("banner-claro.svg", False)):
        (ASSETS / nombre).write_text(banner(oscuro), encoding="utf-8")
        print("generado:", nombre, (ASSETS / nombre).stat().st_size, "bytes")
