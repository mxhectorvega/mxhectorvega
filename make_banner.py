#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Héctor Vega <mxhectorvega@gmail.com>
"""Genera el banner del perfil de GitHub.

Composición centrada sobre un fondo de aurora animada y una retícula de
puntos tenue. Sin ventanas de terminal simuladas ni tarjetas de
especificaciones: la identidad la dan la tipografía y el color, no un
mockup. Un banner que finge ser una captura se lee como plantilla; uno
que solo usa forma y color se lee como marca.

La paleta sale del `foot.ini` del autor (el terminal que él configuró),
que es la definición literal de su identidad visual:

    background #0f0f0f   foreground #dddddd   black   #263640
    red        #d12f2c   green      #819400   yellow  #b08500
    blue       #2587cc   magenta    #696ebf   cyan    #289c93
    white      #bfbaac                        acento  #576ba5

Salida: assets/banner-oscuro.svg y assets/banner-claro.svg
"""

from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ASSETS = RAIZ / "assets"

ANCHO, ALTO = 1280, 340
RADIO = 16

# --- acentos, tomados del foot.ini del autor ---
AZUL = "#2587cc"
VIOLETA = "#576ba5"
CIAN = "#289c93"

FUENTE = "Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"

NOMBRE = "Héctor Vega"
LEMA = "Arreglo lo que no funciona. Desde 2020."
PIE_IZQ = "Linux · dotfiles · suckless · homelab"
PIE_DER = "mxhectorvega.github.io"

#: Lo que corre hoy. Omarchy es Arch, pero decir "Arch" cuando el
#: escritorio es Omarchy es quedarse corto.
CHIPS = ["Omarchy", "Hyprland", "Proxmox", "ZFS", "Docker", "self-hosted"]

#: (nombre, color, cx, cy, r, retardo, duración) de las manchas de aurora.
#: Derivan despacio y con ciclos largos: se percibe vida, no movimiento.
MANCHAS = [
    ("a", AZUL,    "14%", "18%", "62%", "0s",   26),
    ("b", CIAN,    "86%", "24%", "58%", "-9s",  32),
    ("c", VIOLETA, "52%", "92%", "66%", "-17s", 30),
]

TEMAS = {
    "oscuro": {
        "fondo_a": "#07080a",
        "fondo_b": "#12161d",
        "texto": "#f5f7f9",
        "tenue": "#8b96a2",
        "muy_tenue": "#98a4b2",
        "chip_texto": "#cdd6df",
        "chip_borde": "#2f3742",
        "chip_fondo": "#141920",
        "punto": "#ffffff",
        "punto_opacidad": "0.055",
        "aurora_opacidad": "0.62",
    },
    "claro": {
        "fondo_a": "#fcfdfe",
        "fondo_b": "#e6ecf3",
        "texto": "#0e1318",
        "tenue": "#57626e",
        "muy_tenue": "#4e5864",
        "chip_texto": "#39424c",
        "chip_borde": "#cfd7df",
        "chip_fondo": "#ffffff",
        "punto": "#0f1419",
        "punto_opacidad": "0.06",
        "aurora_opacidad": "0.34",
    },
}


# --------------------------------------------------------------- medidas

def ancho_texto(texto: str, tam: float, mono: bool = False) -> float:
    """Ancho aproximado de un texto.

    No se puede medir la fuente real: la elige el visor del SVG, no
    nosotros. Se usa un factor por carácter y se deja holgura, en vez de
    apretar los elementos y arriesgar solapamientos.
    """
    return len(texto) * (0.62 if mono else 0.56) * tam


def ancho_chip(texto: str, tam: float = 13.5, relleno: float = 20) -> float:
    return ancho_texto(texto, tam, mono=True) + relleno * 2


# ------------------------------------------------------------ fragmentos

def defs(t: dict) -> str:
    """Gradientes, retícula y las tres manchas de aurora."""
    manchas = "".join(
        f'''
    <radialGradient id="aurora-{n}" cx="{cx}" cy="{cy}" r="{r}">
      <stop offset="0%" stop-color="{c}" stop-opacity="{t['aurora_opacidad']}"/>
      <stop offset="55%" stop-color="{c}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{c}" stop-opacity="0"/>
    </radialGradient>'''
        for n, c, cx, cy, r, _, _ in MANCHAS)

    return f'''
    <linearGradient id="fondo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t['fondo_a']}"/>
      <stop offset="100%" stop-color="{t['fondo_b']}"/>
    </linearGradient>
    <linearGradient id="regla" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{AZUL}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{AZUL}"/>
      <stop offset="100%" stop-color="{CIAN}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="recorte">
      <rect width="{ANCHO}" height="{ALTO}" rx="{RADIO}"/>
    </clipPath>
    <pattern id="reticula" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.4" cy="1.4" r="1.4" fill="{t['punto']}"
              fill-opacity="{t['punto_opacidad']}"/>
    </pattern>{manchas}'''


def aurora_svg() -> str:
    """Las manchas de color, cada una animada desde dentro.

    `animateTransform` tiene que ser hijo del elemento que anima: en
    `<defs>` no hace nada.
    """
    piezas = []
    for n, _, _, _, _, retardo, dur in MANCHAS:
        piezas.append(f'''
    <rect x="-280" y="-180" width="{ANCHO + 560}" height="{ALTO + 360}"
          fill="url(#aurora-{n})">
      <animateTransform attributeName="transform" type="translate"
                        values="0 0; 32 -20; 0 0" dur="{dur}s"
                        begin="{retardo}" repeatCount="indefinite"
                        calcMode="spline"
                        keySplines="0.42 0 0.58 1; 0.42 0 0.58 1"/>
    </rect>''')
    return "".join(piezas)


def chips_svg(t: dict) -> str:
    """Fila de chips centrada, repartida según el ancho estimado."""
    tam, alto, hueco = 13.5, 36, 12
    anchos = [ancho_chip(c, tam) for c in CHIPS]
    total = sum(anchos) + hueco * (len(CHIPS) - 1)
    x = (ANCHO - total) / 2

    piezas = []
    for chip, ancho in zip(CHIPS, anchos):
        piezas.append(f'''
    <g>
      <rect x="{x:.1f}" y="224" width="{ancho:.1f}" height="{alto}" rx="{alto / 2}"
            fill="{t['chip_fondo']}" stroke="{t['chip_borde']}" stroke-width="1"/>
      <text x="{x + ancho / 2:.1f}" y="{224 + alto / 2 + 4.8:.1f}"
            text-anchor="middle" fill="{t['chip_texto']}"
            font-family="{MONO}" font-size="{tam}">{chip}</text>
    </g>''')
        x += ancho + hueco
    return "".join(piezas)


# ---------------------------------------------------------------- banner

def banner(t: dict) -> str:
    ancho_regla = 148
    x_regla = (ANCHO - ancho_regla) / 2

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}"
     width="{ANCHO}" height="{ALTO}" role="img"
     aria-label="{NOMBRE} — mxhectorvega: Linux, dotfiles, suckless, homelab">
  <title>{NOMBRE} — mxhectorvega</title>
  <defs>{defs(t)}
  </defs>

  <g clip-path="url(#recorte)">
    <rect width="{ANCHO}" height="{ALTO}" fill="url(#fondo)"/>{aurora_svg()}
    <rect width="{ANCHO}" height="{ALTO}" fill="url(#reticula)"/>

    <!-- nombre -->
    <text x="{ANCHO / 2}" y="146" text-anchor="middle" fill="{t['texto']}"
          font-family="{FUENTE}" font-size="58" font-weight="700"
          letter-spacing="-0.8">{NOMBRE}</text>

    <!-- regla de acento -->
    <rect x="{x_regla:.1f}" y="168" width="{ancho_regla}" height="2.5" rx="1.25"
          fill="url(#regla)"/>

    <!-- lema -->
    <text x="{ANCHO / 2}" y="198" text-anchor="middle" fill="{t['tenue']}"
          font-family="{MONO}" font-size="14.5">{LEMA}</text>
{chips_svg(t)}

    <!-- pie -->
    <text x="64" y="314" fill="{t['muy_tenue']}" font-family="{MONO}"
          font-size="12" letter-spacing="1.1">{PIE_IZQ}</text>
    <text x="{ANCHO - 64}" y="314" text-anchor="end" fill="{t['muy_tenue']}"
          font-family="{MONO}" font-size="12" letter-spacing="1.1">{PIE_DER}</text>
  </g>
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for nombre, tema in TEMAS.items():
        ruta = ASSETS / f"banner-{nombre}.svg"
        ruta.write_text(banner(tema), encoding="utf-8")
        print(f"  {ruta.name}  {ruta.stat().st_size} bytes")
