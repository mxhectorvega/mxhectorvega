#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Héctor Vega <mxhectorvega@gmail.com>
"""Genera el banner vectorial del perfil de GitHub.

Paleta tomada del escudo de la Capitanía: azul marino institucional (#00002e),
verde de la costa (#007234) y dorado del cabo del anillo. El escudo se embebe
en base64 para que el banner sea un archivo autocontenido.

Composición en tres columnas —escudo · identidad · panel técnico— para que el
peso visual no se cargue a la izquierda.

Salida: assets/banner-oscuro.svg y assets/banner-claro.svg
"""

from __future__ import annotations

import base64
import math
from io import BytesIO
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ASSETS = RAIZ / "assets"

ANCHO, ALTO = 1280, 340
ESCUDO = 196

# Paleta
MARINO = "#00002e"
MARINO_CLARO = "#0d1b3e"
AZUL = "#4a90d9"
AZUL_TENUE = "#9dc0e6"
GRIS = "#a8bfd8"
DORADO = "#c8a44a"
BLANCO = "#f7f7f7"

NOMBRE = "Héctor Vega"
LINEA1 = "Secretaría de Marina · Autoridad Marítima Nacional"
LINEA2 = "Capitanía de Puerto Regional en Veracruz"
LINEA3 = "Departamento de TIC y Meteorología"
LEMA = "Infraestructura, redes y sistemas para la operación portuaria"
COORD = "19.20° N · 96.11° O"
TZ = "UTC−6 · CST"

FUENTE = "Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
SERIF = "Georgia, Times New Roman, serif"


def escudo_b64() -> str:
    """Escudo recortado en círculo, en base64, para embeber en el SVG."""
    from PIL import Image, ImageDraw

    im = Image.open(ASSETS / "escudo.jpg").convert("RGB")
    lado = min(im.size)
    im = im.crop(((im.width - lado) // 2, (im.height - lado) // 2,
                  (im.width - lado) // 2 + lado, (im.height - lado) // 2 + lado))
    im = im.resize((ESCUDO * 2, ESCUDO * 2), Image.LANCZOS)
    mascara = Image.new("L", (ESCUDO * 4, ESCUDO * 4), 0)
    ImageDraw.Draw(mascara).ellipse([0, 0, ESCUDO * 4 - 1, ESCUDO * 4 - 1], fill=255)
    mascara = mascara.resize((ESCUDO * 2, ESCUDO * 2), Image.LANCZOS)
    salida = Image.new("RGBA", (ESCUDO * 2, ESCUDO * 2), (0, 0, 0, 0))
    salida.paste(im.convert("RGBA"), (0, 0), mascara)
    buf = BytesIO()
    salida.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def radar(cx: float, cy: float) -> str:
    """Motivo de radar: aros concéntricos tenues y radios cada 30°."""
    partes = []
    for r in (60, 110, 160, 210, 260, 310, 360):
        op = max(0.025, 0.085 - r / 5200)
        partes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" '
                      f'stroke="{AZUL}" stroke-width="1" opacity="{op:.3f}"/>')
    for g in range(0, 360, 30):
        x = cx + 360 * math.cos(math.radians(g))
        y = cy + 360 * math.sin(math.radians(g))
        partes.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" '
                      f'stroke="{AZUL}" stroke-width="1" opacity="0.045"/>')
    return "".join(partes)


def panel(x: float, y: float, ancho: float, alto: float, oscuro: bool) -> str:
    """Panel técnico a la derecha: le da peso y equilibra la composición."""
    tx = GRIS if oscuro else AZUL_TENUE
    relleno = "#050a16" if oscuro else "#08122a"
    return f'''
  <g>
    <rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="10"
          fill="{relleno}" fill-opacity="0.55"
          stroke="{AZUL}" stroke-opacity="0.28" stroke-width="1"/>
    <rect x="{x}" y="{y}" width="3" height="{alto}" rx="1.5" fill="{DORADO}"
          fill-opacity="0.85"/>

    <text x="{x + 26}" y="{y + 40}" fill="{tx}" font-size="12"
          font-family="{MONO}" letter-spacing="2.2" opacity="0.75">SISTEMA</text>
    <text x="{x + 26}" y="{y + 66}" fill="{BLANCO}" font-size="19" font-weight="600"
          font-family="{FUENTE}" letter-spacing="0.3">SIMMOP Veracruz</text>

    <line x1="{x + 26}" y1="{y + 86}" x2="{x + ancho - 26}" y2="{y + 86}"
          stroke="{AZUL}" stroke-opacity="0.22" stroke-width="1"/>

    <text x="{x + 26}" y="{y + 112}" fill="{tx}" font-size="12"
          font-family="{MONO}" letter-spacing="2.2" opacity="0.75">PUERTO</text>
    <text x="{x + 26}" y="{y + 136}" fill="{BLANCO}" font-size="15"
          font-family="{MONO}" letter-spacing="0.6">{COORD}</text>
    <text x="{x + 26}" y="{y + 158}" fill="{tx}" font-size="13"
          font-family="{MONO}" letter-spacing="0.6" opacity="0.8">{TZ}</text>
  </g>'''


def banner(oscuro: bool) -> str:
    fondo_a = "#050912" if oscuro else "#0a1226"
    fondo_b = MARINO if oscuro else MARINO_CLARO
    tx_nombre = BLANCO
    tx_sec = GRIS if oscuro else AZUL_TENUE
    b64 = escudo_b64()
    cx_esc = 46 + ESCUDO / 2
    tx = 46 + ESCUDO + 46

    pan_ancho, pan_alto = 292, 200
    pan_x = ANCHO - 46 - pan_ancho
    pan_y = (ALTO - pan_alto) / 2

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}"
     width="{ANCHO}" height="{ALTO}" role="img"
     aria-label="{NOMBRE} — {LINEA1}">
  <defs>
    <linearGradient id="fondo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{fondo_a}"/>
      <stop offset="55%" stop-color="{fondo_b}"/>
      <stop offset="100%" stop-color="{fondo_a}"/>
    </linearGradient>
    <radialGradient id="brillo" cx="72%" cy="42%" r="60%">
      <stop offset="0%" stop-color="{AZUL}" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="{AZUL}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="oro" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{DORADO}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{DORADO}" stop-opacity="0.15"/>
    </linearGradient>
  </defs>

  <rect width="{ANCHO}" height="{ALTO}" rx="16" fill="url(#fondo)"/>
  <rect width="{ANCHO}" height="{ALTO}" rx="16" fill="url(#brillo)"/>
  {radar(960, 170)}

  <circle cx="{cx_esc}" cy="170" r="{ESCUDO / 2 + 6}" fill="none"
          stroke="{DORADO}" stroke-width="1.5" opacity="0.5"/>
  <image x="46" y="{170 - ESCUDO / 2}" width="{ESCUDO}" height="{ESCUDO}"
         href="data:image/png;base64,{b64}"/>

  <text x="{tx}" y="104" fill="{tx_nombre}" font-size="50" font-weight="700"
        font-family="{FUENTE}" letter-spacing="-0.5">{NOMBRE}</text>

  <rect x="{tx}" y="124" width="132" height="3" rx="1.5" fill="url(#oro)"/>

  <text x="{tx}" y="160" fill="{tx_sec}" font-size="18"
        font-family="{FUENTE}" letter-spacing="0.2">{LINEA1}</text>
  <text x="{tx}" y="187" fill="{tx_sec}" font-size="18"
        font-family="{FUENTE}" letter-spacing="0.2">{LINEA2}</text>
  <text x="{tx}" y="214" fill="{tx_sec}" font-size="15" opacity="0.85"
        font-family="{FUENTE}" letter-spacing="0.2">{LINEA3}</text>

  <text x="{tx}" y="262" fill="{AZUL}" font-size="16" font-style="italic"
        font-family="{SERIF}">{LEMA}</text>

  <text x="{tx}" y="296" fill="{tx_sec}" font-size="12.5" opacity="0.7"
        font-family="{MONO}" letter-spacing="1.4">mxhectorvega.github.io</text>
{panel(pan_x, pan_y, pan_ancho, pan_alto, oscuro)}
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for nombre, oscuro in (("banner-oscuro.svg", True), ("banner-claro.svg", False)):
        (ASSETS / nombre).write_text(banner(oscuro), encoding="utf-8")
        print("generado:", nombre, (ASSETS / nombre).stat().st_size, "bytes")
