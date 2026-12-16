#!/usr/bin/env python3
"""Pone el título a un póster de capítulo, con la misma tipografía en todos (guía de arte, `diseno/arte/README.md`).

Gemini cambia las letras y se come las tildes, así que el póster se genera sin texto, con el quinto inferior oscuro, y
el título se pone aquí: «CAPÍTULO N» pequeño y el título grande debajo, centrados, en Zilla Slab Bold
(`tools/fuentes/`, licencia OFL) color hueso, con una sombra suave y un desgaste ligero. Los dígitos de la fuente son
de estilo antiguo (bajan de la línea base); se suben para que se alineen con las mayúsculas.

Uso:
  python3 tools/titulo_poster.py <póster sin título> <salida> --capitulo 3 --titulo "La Huida"

El título se pasa a mayúsculas. Medidas pensadas para pósters de 832×1248 (lo que da Gemini en 2:3); en otro tamaño se
escalan en proporción al ancho. Si el título no cabe en el 90 % del ancho, se reduce. Código de salida 0 = guardado.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

FUENTE = Path(__file__).parent / "fuentes" / "ZillaSlab-Bold.ttf"
COLOR = (232, 225, 208)
SOMBRA = (5, 8, 10)


def capa(tamano_lienzo, texto, tam, centro_y, espaciado):
    """Máscara con una línea de texto centrada en horizontal y con su altura de mayúscula centrada en centro_y."""
    ancho, alto = tamano_lienzo
    fuente = ImageFont.truetype(str(FUENTE), tam)
    anchos = [fuente.getlength(c) for c in texto]
    total = sum(anchos) + espaciado * (len(texto) - 1)
    if total > ancho * 0.9:
        return capa(tamano_lienzo, texto, int(tam * ancho * 0.9 / total), centro_y, espaciado)
    mascara = Image.new("L", (ancho, alto), 0)
    dibujo = ImageDraw.Draw(mascara)
    base = centro_y - fuente.getbbox("H", anchor="ls")[1] / 2
    x = (ancho - total) / 2
    for c, a in zip(texto, anchos):
        bajada = fuente.getbbox(c, anchor="ls")[3] if c.isdigit() else 0
        dibujo.text((x, base - bajada), c, font=fuente, fill=255, anchor="ls")
        x += a + espaciado
    return mascara


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("poster")
    p.add_argument("salida")
    p.add_argument("--capitulo", required=True)
    p.add_argument("--titulo", required=True)
    a = p.parse_args()

    im = Image.open(a.poster).convert("RGB")
    ancho, alto = im.size
    k = ancho / 832
    mascara = ImageChops.lighter(
        capa(im.size, f"CAPÍTULO {a.capitulo}", round(44 * k), alto - round(163 * k), 6 * k),
        capa(im.size, a.titulo.upper(), round(120 * k), alto - round(88 * k), 10 * k),
    )
    ruido = Image.effect_noise(im.size, 90).filter(ImageFilter.GaussianBlur(0.8))
    ruido = ruido.point(lambda v: 255 if v > 70 else 120)
    sombra = mascara.filter(ImageFilter.GaussianBlur(6 * k)).point(lambda v: int(v * 0.85))
    im.paste(SOMBRA, (0, 0), sombra)
    im.paste(COLOR, (0, 0), ImageChops.multiply(mascara, ruido))
    im.save(a.salida)
    print(f"Guardado: {a.salida}")


if __name__ == "__main__":
    main()
