"""Generate OpenGraph images for ai.gti.dev using the Cliche Sans font."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = Path(r"C:\Users\Gio\Documents\Projetos\cliche-sans\source\inter-regular.ttf")
OUT = Path(r"C:\Users\Gio\Documents\ai-site\public")

W, H = 1200, 630
BG = (10, 11, 13)
SURFACE = (18, 20, 23)
TEXT = (244, 245, 247)
MUTED = (120, 124, 130)
ACCENT = (255, 107, 53)


def wavy(draw, x0, x1, y, amplitude=14, cycles=9, color=ACCENT, width=7):
    """Draw the font's signature red squiggle as a sine wave."""
    import math

    points = []
    steps = cycles * 16
    for i in range(steps + 1):
        t = i / steps
        x = x0 + (x1 - x0) * t
        yv = y - amplitude * math.sin(t * math.tau * cycles)
        points.append((x, yv))
    draw.line(points, fill=color, width=width, joint="curve")


def base(canvas):
    image = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(image)
    # Thin orange top rule, matching the site's accent bar.
    draw.rectangle([0, 0, W, 6], fill=ACCENT)
    return image, draw


def main():
    font_big = ImageFont.truetype(str(FONT), 92)
    font_mid = ImageFont.truetype(str(FONT), 44)
    font_small = ImageFont.truetype(str(FONT), 30)

    # Homepage card.
    image, draw = base(None)
    draw.text((90, 150), "GTI AI", fill=TEXT, font=font_big)
    draw.text((90, 270), "Pesquisa em modelos justos.", fill=MUTED, font=font_mid)
    draw.text((90, 340), "Dados com origem.", fill=MUTED, font=font_mid)
    wavy(draw, 90, 470, 260)
    draw.text((90, 520), "ai.gti.dev", fill=ACCENT, font=font_small)
    image.save(OUT / "og.png", optimize=True)

    # Cliche Sans card: show the font marking its own sentence.
    image, draw = base(None)
    draw.text((80, 120), "Clichê Sans", fill=TEXT, font=font_big)
    wavy(draw, 80, 660, 235)
    draw.text((80, 300), "Uma fonte que sublinha clichês", fill=MUTED, font=font_mid)
    draw.text((80, 360), "de IA enquanto você digita.", fill=MUTED, font=font_mid)
    draw.text((80, 460), "Não é apenas uma ferramenta, é um hábito.", fill=TEXT, font=font_small)
    wavy(draw, 80, 640, 510)
    draw.text((80, 540), "ai.gti.dev/cliche-sans", fill=ACCENT, font=font_small)
    image.save(OUT / "cliche-sans" / "og.png", optimize=True)

    for path in (OUT / "og.png", OUT / "cliche-sans" / "og.png"):
        print(path, path.stat().st_size)


if __name__ == "__main__":
    main()
