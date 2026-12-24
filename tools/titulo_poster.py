#!/usr/bin/env python3
"""Pone el título a un póster de capítulo, con la misma tipografía en todos (guía de arte, `diseno/arte/README.md`).

Gemini cambia las letras y se come las tildes, así que el póster se genera sin texto, con el quinto inferior oscuro, y
el título se pone aquí: «CAPÍTULO N» pequeño y el título grande debajo, centrados, en Zilla Slab Bold
(`tools/fuentes/`, licencia OFL) color hueso, con una sombra suave y un desgaste ligero. Los dígitos de la fuente son
de estilo antiguo: unos bajan de la línea base y el 0, el 1 y el 2 miden menos que las mayúsculas. Se suben o se agrandan
para que todos queden a la altura de las mayúsculas.

Uso:
  python3 tools/titulo_poster.py <póster sin título> <salida> --capitulo 3 --titulo "La Huida"
  python3 tools/titulo_poster.py <póster sin título> <salida> --capitulo 4 --avance [--centro 602]
  python3 tools/titulo_poster.py <póster con título> <salida> --franja "It's ready" "Release date 01.01.2027" [--centro 602]

Con `--avance` no pone el título: cruza el póster con una franja oscura, casi opaca, con «COMING SOON» y «CAPÍTULO N»
debajo (para anunciar un capítulo sin publicar). `--centro` es la altura del centro de la franja, en píxeles del póster
(por defecto, la mitad): se elige para que tape a los personajes sin que asome un trozo de cabeza por arriba.

Con `--franja` la franja lleva las dos líneas que se le den, la primera grande y la segunda pequeña (para anunciar el
estreno, sobre el póster ya con título). No necesita `--capitulo`.

Los textos se pasan a mayúsculas, y el apóstrofo recto, a tipográfico. Medidas pensadas para pósters de 832×1248 (lo que da Gemini en 2:3); en otro tamaño se
escalan en proporción al ancho. Si una línea no cabe en el 90 % del ancho, se reduce. Código de salida 0 = guardado.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

FUENTE = Path(__file__).parent / "fuentes" / "ZillaSlab-Bold.ttf"
COLOR = (232, 225, 208)
SOMBRA = (5, 8, 10)
FRANJA = (12, 18, 24)


def fuente_de(c, fuente):
    """La fuente para un carácter: la misma, salvo en los dígitos más bajos que las mayúsculas, que se agrandan."""
    if not c.isdigit():
        return fuente
    mayuscula = -fuente.getbbox("H", anchor="ls")[1]
    _, arriba, _, abajo = fuente.getbbox(c, anchor="ls")
    if abajo - arriba >= mayuscula * 0.95:
        return fuente
    return fuente.font_variant(size=round(fuente.size * mayuscula / (abajo - arriba)))


def capa(tamano_lienzo, texto, tam, centro_y, espaciado):
    """Máscara con una línea de texto centrada en horizontal y con su altura de mayúscula centrada en centro_y."""
    ancho, alto = tamano_lienzo
    fuente = ImageFont.truetype(str(FUENTE), tam)
    fuentes = [fuente_de(c, fuente) for c in texto]
    anchos = [f.getlength(c) for f, c in zip(fuentes, texto)]
    total = sum(anchos) + espaciado * (len(texto) - 1)
    if total > ancho * 0.9:
        return capa(tamano_lienzo, texto, int(tam * ancho * 0.9 / total), centro_y, espaciado)
    mascara = Image.new("L", (ancho, alto), 0)
    dibujo = ImageDraw.Draw(mascara)
    base = centro_y - fuente.getbbox("H", anchor="ls")[1] / 2
    x = (ancho - total) / 2
    for c, f, a in zip(texto, fuentes, anchos):
        bajada = f.getbbox(c, anchor="ls")[3] if c.isdigit() else 0
        dibujo.text((x, base - bajada), c, font=f, fill=255, anchor="ls")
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
        capa(im.size, texto.upper().replace("'", "’"), round(120 * k), alto - round(88 * k), 10 * k),
    ), k)


def franja_avance(capitulo):
    """Las líneas de la franja: texto, tamaño, altura respecto al centro y espaciado."""
    return [("COMING SOON", 112, -24, 8), (f"CAPÍTULO {capitulo}", 44, 62, 6)]


def franja_libre(grande, pequena):
    return [(grande, 124, -26, 8), (pequena, 44, 64, 5)]


def franja(im, lineas_texto, centro):
    """Franja oscura de lado a lado, casi opaca, con una línea grande y otra pequeña debajo."""
    ancho, alto = im.size
    k = ancho / 832
    medio = round(132 * k)
    if not medio <= centro <= alto - medio:
        raise SystemExit(f"La franja se sale del póster: --centro entre {medio} y {alto - medio}")
    fondo = Image.blend(im.filter(ImageFilter.GaussianBlur(22 * k)), Image.new("RGB", im.size, FRANJA), 0.8)
    zona = Image.new("L", im.size, 0)
    ImageDraw.Draw(zona).rectangle((0, centro - medio, ancho, centro + medio), fill=255)
    im.paste(SOMBRA, (0, 0), zona.filter(ImageFilter.GaussianBlur(16 * k)).point(lambda v: int(v * 0.75)))
    im.paste(fondo, (0, 0), zona)
    mascara = ImageChops.lighter(*(
        capa(im.size, texto.upper().replace("'", "’"), round(tam * k), centro + round(dy * k), espaciado * k)
        for texto, tam, dy, espaciado in lineas_texto
    ))
    grosor, margen = round(k), round(14 * k)
    lineas = ImageDraw.Draw(mascara)
    for y in (centro - medio + margen, centro + medio - margen):
        lineas.rectangle((0, y - grosor, ancho, y + grosor), fill=200)
    pintar(im, mascara, k)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("poster")
    p.add_argument("salida")
    p.add_argument("--capitulo", help="obligatorio con --titulo y --avance")
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--titulo")
    modo.add_argument("--avance", action="store_true")
    modo.add_argument("--franja", nargs=2, metavar=("GRANDE", "PEQUEÑA"))
    p.add_argument("--centro", type=int, metavar="Y", help="con --avance o --franja: centro de la franja, en píxeles del póster")
    a = p.parse_args()
    if a.centro is not None and a.titulo is not None:
        p.error("--centro solo vale con --avance o --franja")
    if a.capitulo is None and not a.franja:
        p.error("falta --capitulo")
    if a.franja and not all(t.strip() for t in a.franja):
        p.error("--franja necesita las dos líneas con texto")

    im = Image.open(a.poster).convert("RGB")
    if a.titulo is None:
        lineas = franja_libre(*a.franja) if a.franja else franja_avance(a.capitulo)
        franja(im, lineas, im.size[1] // 2 if a.centro is None else a.centro)
    else:
        titulo(im, a.capitulo, a.titulo)
    im.save(a.salida)
    print(f"Guardado: {a.salida}")


if __name__ == "__main__":
    main()
