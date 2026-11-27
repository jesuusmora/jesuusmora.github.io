"""Genera las imágenes optimizadas a partir de foto.jpg (sin modificar el original).

- img/foto.webp      recorte vertical 4:5 para la web y el CV con foto (<= 150 KB)
- img/og-image.jpg   1200x630 para Open Graph (LinkedIn / WhatsApp)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "foto.jpg"
OUT = ROOT / "img"
OUT.mkdir(exist_ok=True)

BG = (13, 15, 18)
ACCENT = (255, 90, 79)
TEXT = (236, 238, 241)
MUTED = (160, 168, 178)


def font(names, size):
    for n in names:
        p = Path("C:/Windows/Fonts") / n
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def main():
    img = ImageOps.exif_transpose(Image.open(SRC)).convert("RGB")
    w, h = img.size

    # Recorte 4:5 (vertical), anclado arriba para conservar la cabeza
    target_h = min(h, round(w * 5 / 4))
    target_w = min(w, round(target_h * 4 / 5))
    left = (w - target_w) // 2
    portrait = img.crop((left, 0, left + target_w, target_h))
    portrait.save(OUT / "foto.webp", "WEBP", quality=84, method=6)

    # Imagen Open Graph 1200x630
    og = Image.new("RGB", (1200, 630), BG)
    ph = portrait.resize((round(630 * portrait.width / portrait.height), 630), Image.LANCZOS)
    og.paste(ph, (1200 - ph.width, 0))
    # degradado para fundir la foto con el fondo
    grad = Image.new("L", (220, 630))
    gd = ImageDraw.Draw(grad)
    for x in range(220):
        gd.line([(x, 0), (x, 630)], fill=int(255 * (1 - x / 219)))
    og.paste(Image.new("RGB", (220, 630), BG), (1200 - ph.width, 0), grad)

    d = ImageDraw.Draw(og)
    f_small = font(["consola.ttf", "cour.ttf"], 26)
    f_name = font(["segoeuib.ttf", "arialbd.ttf"], 58)
    f_tag = font(["segoeui.ttf", "arial.ttf"], 34)
    f_role = font(["segoeui.ttf", "arial.ttf"], 26)

    d.ellipse((72, 78, 94, 100), fill=ACCENT)
    d.text((108, 74), "REC  ·  PORTFOLIO", font=f_small, fill=MUTED)
    d.text((70, 200), "Jesús Mora", font=f_name, fill=TEXT)
    d.text((70, 268), "Pérez de León", font=f_name, fill=TEXT)
    d.rectangle((72, 362, 152, 368), fill=ACCENT)
    d.text((70, 392), "De la edición al código.", font=f_tag, fill=ACCENT)
    d.text((70, 452), "Operador de cámara · Editor de vídeo", font=f_role, fill=MUTED)
    d.text((70, 490), "Sistemas, redes y desarrollo", font=f_role, fill=MUTED)
    # esquinas de visor
    c, L, t = ACCENT, 34, 4
    for (x, y, dx, dy) in [(30, 30, 1, 1), (1170, 30, -1, 1), (30, 600, 1, -1), (1170, 600, -1, -1)]:
        d.rectangle(sorted([x, x + dx * L])[:1] + [y] + sorted([x, x + dx * L])[1:] + [y + dy * t] if dy > 0 else
                    [min(x, x + dx * L), y + dy * t, max(x, x + dx * L), y], fill=c)
        d.rectangle([x if dx > 0 else x - t, min(y, y + dy * L), x + t if dx > 0 else x, max(y, y + dy * L)], fill=c)
    og.save(OUT / "og-image.jpg", "JPEG", quality=86, optimize=True, progressive=True)

    for f in ("foto.webp", "og-image.jpg"):
        p = OUT / f
        print(f"{f}: {Image.open(p).size} {p.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
