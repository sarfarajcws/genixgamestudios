"""Builds every logo / favicon variant from one source logo (transparent PNG, light text).
Usage: python3 scripts-dev/make-brand.py brand-source/logo.png   (needs Pillow)"""
import colorsys, sys
from pathlib import Path
from PIL import Image, ImageDraw

src = Image.open(sys.argv[1]).convert('RGBA')
out = Path('public/images/brand'); fav = Path('public/favicon')
out.mkdir(parents=True, exist_ok=True); fav.mkdir(parents=True, exist_ok=True)

# Crop boxes are specific to the supplied GENIX logo.
mark = src.crop((310, 165, 804, 520))
genix = src.crop((921, 190, 1855, 393))
studios = src.crop((956, 418, 1851, 480))
full = src.crop((300, 155, 1865, 550))
INK, PURPLE = (18, 19, 28), (139, 61, 255)

def ink(im):
    """Turn the white/grey lettering dark for light backgrounds; keep purple."""
    im = im.copy(); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and colorsys.rgb_to_hsv(r/255, g/255, b/255)[1] < .25:
                px[x, y] = (*INK, a)
    return im

def purple_mark(top, bottom):
    """The mark re-filled with a diagonal gradient, using its own alpha."""
    w, h = mark.size
    grad = Image.new('RGBA', (w, h))
    px = grad.load()
    for y in range(h):
        for x in range(w):
            t = (x / w + y / h) / 2
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)) + (255,)
    grad.putalpha(mark.split()[3])
    return grad

def lockup(m, g, s, height):
    """Stacked header lockup: mark on the left, GENIX over GAME STUDIOS."""
    W, H = 494 + 90 + 934, 355
    c = Image.new('RGBA', (W, H))
    c.alpha_composite(m, (0, 0))
    g2 = g
    s2 = s.resize((934, round(s.height * 934 / s.width * 1.2)), Image.LANCZOS)
    top = (H - (g2.height + 40 + s2.height)) // 2
    c.alpha_composite(g2, (584, top))
    c.alpha_composite(s2, (584, top + g2.height + 40))
    return c.resize((round(W * height / H), height), Image.LANCZOS)

full_light = ink(full)
# keep the pale part of the mark visible on light backgrounds
light_mark = purple_mark((182, 107, 255), (122, 40, 245))
full_light.paste((0, 0, 0, 0), (0, 0, 520, full.height))
full_light.alpha_composite(light_mark, (10, 10))

for theme, m, g, s, f in (('dark', mark, genix, studios, full),
                          ('light', light_mark, ink(genix), ink(studios), full_light)):
    lockup(m, g, s, 120).save(out / f'logo-header-desktop-{theme}.png', optimize=True)
    lockup(m, g, s, 120).save(out / f'logo-header-mobile-{theme}.png', optimize=True)
    f.resize((640, round(f.height * 640 / f.width)), Image.LANCZOS).save(out / f'logo-footer-{theme}.png', optimize=True)

purple_mark((182, 107, 255), (139, 61, 255)).resize((247, 178), Image.LANCZOS).save(out / 'mark.png', optimize=True)

def icon(size, radius=0.22):
    S = 512
    c = Image.new('RGBA', (S, S))
    ImageDraw.Draw(c).rounded_rectangle((0, 0, S - 1, S - 1), int(S * radius), fill=(11, 13, 20, 255))
    m = purple_mark((196, 135, 255), PURPLE).resize((400, round(355 * 400 / 494)), Image.LANCZOS)
    c.alpha_composite(m, ((S - m.width) // 2, (S - m.height) // 2))
    return c.resize((size, size), Image.LANCZOS)

icon(32).save(fav / 'favicon-32.png'); icon(192).save(fav / 'icon-192.png')
icon(180, 0).save(fav / 'apple-touch-icon.png')
icon(48).save('public/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
