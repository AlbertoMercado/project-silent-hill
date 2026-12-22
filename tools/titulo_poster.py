#!/usr/bin/env python3
"""Pone el título a un póster de capítulo, con la misma tipografía en todos (guía de arte, `diseno/arte/README.md`).

Gemini cambia las letras y se come las tildes, así que el póster se genera sin texto, con el quinto inferior oscuro, y
el título se pone aquí: «CAPÍTULO N» pequeño y el título grande debajo, centrados, en Zilla Slab Bold
(`tools/fuentes/`, licencia OFL) color hueso, con una sombra suave y un desgaste ligero. Los dígitos de la fuente son
de estilo antiguo (bajan de la línea base); se suben para que se alineen con las mayúsculas.

Uso:
  python3 tools/titulo_poster.py <póster sin título> <salida> --capitulo 3 --titulo "La Huida"
  python3 tools/titulo_poster.py <póster sin título> <salida> --capitulo 4 --avance [--centro 602]

Con `--avance` no pone el título: cruza el póster con una franja oscura, casi opaca, con «COMING SOON» y «CAPÍTULO N»
debajo (para anunciar un capítulo sin publicar). `--centro` es la altura del centro de la franja, en píxeles del póster
(por defecto, la mitad): se elige para que tape a los personajes sin que asome un trozo de cabeza por arriba.

El título se pasa a mayúsculas. Medidas pensadas para pósters de 832×1248 (lo que da Gemini en 2:3); en otro tamaño se
escalan en proporción al ancho. Si el título no cabe en el 90 % del ancho, se reduce. Código de salida 0 = guardado.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

FUENTE = Path(__file__).parent / "fuentes" / "ZillaSlab-Bold.ttf"
COLOR = (232, 225, 208)
SOMBRA = (5, 8, 10)
FRANJA = (12, 18, 24)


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


def pintar(im, mascara, k):
    """Pinta la máscara del texto en color hueso, con sombra suave y desgaste ligero."""
    ruido = Image.effect_noise(im.size, 90).filter(ImageFilter.GaussianBlur(0.8))
    ruido = ruido.point(lambda v: 255 if v > 70 else 120)
    sombra = mascara.filter(ImageFilter.GaussianBlur(6 * k)).point(lambda v: int(v * 0.85))
    im.paste(SOMBRA, (0, 0), sombra)
    im.paste(COLOR, (0, 0), ImageChops.multiply(mascara, ruido))


def titulo(im, capitulo, texto):
    alto = im.size[1]
    k = im.size[0] / 832
    pintar(im, ImageChops.lighter(
        capa(im.size, f"CAPÍTULO {capitulo}", round(44 * k), alto - round(163 * k), 6 * k),
        capa(im.size, texto.upper(), round(120 * k), alto - round(88 * k), 10 * k),
    ), k)


def avance(im, capitulo, centro):
    """Franja oscura de lado a lado, casi opaca, con «COMING SOON» y «CAPÍTULO N» debajo."""
    ancho, alto = im.size
    k = ancho / 832
    medio = round(132 * k)
    if not medio <= centro <= alto - medio:
        raise SystemExit(f"La franja se sale del póster: --centro entre {medio} y {alto - medio}")
    fondo = Image.blend(im.filter(ImageFilter.GaussianBlur(22 * k)), Image.new("RGB", im.size, FRANJA), 0.8)
    franja = Image.new("L", im.size, 0)
    ImageDraw.Draw(franja).rectangle((0, centro - medio, ancho, centro + medio), fill=255)
    im.paste(SOMBRA, (0, 0), franja.filter(ImageFilter.GaussianBlur(16 * k)).point(lambda v: int(v * 0.75)))
    im.paste(fondo, (0, 0), franja)
    mascara = ImageChops.lighter(
        capa(im.size, "COMING SOON", round(112 * k), centro - round(24 * k), 8 * k),
        capa(im.size, f"CAPÍTULO {capitulo}", round(44 * k), centro + round(62 * k), 6 * k),
    )
    grosor, margen = round(k), round(14 * k)
    lineas = ImageDraw.Draw(mascara)
    for y in (centro - medio + margen, centro + medio - margen):
        lineas.rectangle((0, y - grosor, ancho, y + grosor), fill=200)
    pintar(im, mascara, k)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("poster")
    p.add_argument("salida")
    p.add_argument("--capitulo", required=True)
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--titulo")
    modo.add_argument("--avance", action="store_true")
    p.add_argument("--centro", type=int, metavar="Y", help="con --avance: centro de la franja, en píxeles del póster")
    a = p.parse_args()
    if a.centro is not None and not a.avance:
        p.error("--centro solo vale con --avance")

    im = Image.open(a.poster).convert("RGB")
    if a.avance:
        avance(im, a.capitulo, im.size[1] // 2 if a.centro is None else a.centro)
    else:
        titulo(im, a.capitulo, a.titulo)
    im.save(a.salida)
    print(f"Guardado: {a.salida}")


if __name__ == "__main__":
    main()
