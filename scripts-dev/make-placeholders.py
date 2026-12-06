"""Draws the temporary game-themed artwork (SVG -> WebP).
Needs Pillow and Playwright for Python. Only needed if you want to regenerate placeholders:
replacing an image is just overwriting the .webp file."""
import io, math, random
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path('public/images')

def grad(i, stops, x2=0, y2=1):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'

def ridge(rng, w, h, base, amp, fill, step=60, op=1):
    pts = [f'0,{h}'] + [f'{x},{base + rng.uniform(-amp, amp):.0f}' for x in range(0, w + step * 2, step)] + [f'{w},{h}']
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" opacity="{op}"/>'

def pine(x, y, s, fill):
    p = ''.join(f'<polygon points="{x},{y-s+i*s*.2:.0f} {x-s*(.16+i*.07):.0f},{y-s*.55+i*s*.2:.0f} {x+s*(.16+i*.07):.0f},{y-s*.55+i*s*.2:.0f}"/>' for i in range(3))
    return f'<g fill="{fill}">{p}<rect x="{x-s*.03:.0f}" y="{y-s*.2:.0f}" width="{s*.06:.0f}" height="{s*.25:.0f}"/></g>'

def pines(rng, w, base, s, fill, n, avoid=None):
    out = ''
    for i in range(n):
        x = i * w / n + rng.uniform(-15, 15)
        if avoid and avoid[0] < x < avoid[1]: continue
        out += pine(round(x), round(base + rng.uniform(-10, 14)), s * rng.uniform(.65, 1.15), fill)
    return out

def arch(x, y, s, fill):
    return (f'<g fill="{fill}"><path d="M{x} {y}V{y-s}H{x+s*.9}V{y}H{x+s*.68}V{y-s*.5}'
            f'A{s*.23} {s*.23} 0 0 0 {x+s*.22} {y-s*.5}V{y}Z"/>'
            f'<rect x="{x-s*.07}" y="{y-s*1.1}" width="{s*1.04}" height="{s*.11}"/></g>')

def island(x, y, w, rock, top, ruin=None, fall=False):
    d = w * .55
    s = f'<path d="M{x} {y}L{x+w} {y}L{x+w*.82} {y+d*.45}L{x+w*.62} {y+d*.55}L{x+w*.5} {y+d}L{x+w*.36} {y+d*.5}L{x+w*.14} {y+d*.4}Z" fill="{rock}"/>'
    if fall:
        s += f'<rect x="{x+w*.7}" y="{y}" width="{w*.07}" height="{w*1.1}" fill="#dff6ff" opacity=".75"/>'
    s += f'<rect x="{x-4}" y="{y-9}" width="{w+8}" height="16" rx="7" fill="{top}"/>'
    if ruin: s += arch(x + w * .22, y - 6, w * .3, ruin)
    return s

def hero_kid(x, y, s):
    """Small generic adventurer silhouette with a scarf; feet at (x,y)."""
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M-4 -74 C-30 -78 -48 -62 -78 -66 C-56 -52 -34 -60 -6 -62Z" fill="#c8323c"/>
<rect x="-15" y="-32" width="11" height="32" rx="4" fill="#232a3f"/><rect x="4" y="-32" width="11" height="32" rx="4" fill="#232a3f"/>
<rect x="-19" y="-72" width="38" height="46" rx="12" fill="#35405c"/><rect x="-22" y="-68" width="24" height="34" rx="8" fill="#6b5036"/>
<circle cx="2" cy="-92" r="19" fill="#e5ab86"/><path d="M-19 -92C-22 -122 24 -124 23 -96L12 -102L4 -94L-4 -103L-9 -86Z" fill="#1d1a2b"/>
<rect x="-12" y="-78" width="28" height="10" rx="5" fill="#d93a42"/></g>'''

def cloud(x, y, s, op=.85):
    return f'<g fill="#eaf6ff" opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{90*s}" ry="{24*s}"/><circle cx="{x-30*s}" cy="{y-14*s}" r="{30*s}"/><circle cx="{x+22*s}" cy="{y-24*s}" r="{38*s}"/></g>'

def hero(w=1600, h=640):
    rng = random.Random(4)
    s = f'<defs>{grad("sky", [(0, "#0d3f8f"), (.55, "#3f93dc"), (1, "#bfe6f7")])}</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>'
    s += '<circle cx="930" cy="70" r="190" fill="#cfe6ff" opacity=".8"/>'
    for cx, cy, r in [(860, 60, 30), (990, 130, 44), (940, 10, 20), (1050, 40, 24)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#9fc4ee" opacity=".5"/>'
    for x, y, k in [(300, 250, 1.4), (780, 280, 1.8), (1120, 230, 1.1), (1480, 120, .9), (560, 150, .7)]:
        s += cloud(x, y, k)
    s += ridge(rng, w, h, 400, 55, '#5b9fc4', 90)
    s += ridge(rng, w, h, 470, 45, '#2f7390', 70)
    for x, y, wd in [(1060, 310, 190), (1290, 190, 230), (900, 390, 120), (1420, 360, 180)]:
        s += island(x, y, wd, '#2b4a63', '#4f8f4a', '#3d5875', fall=wd > 150)
    s += arch(1310, 184, 90, '#34506e') + arch(1420, 184, 55, '#34506e')
    s += ridge(rng, w, h, 545, 30, '#1d4a4e', 55)
    s += f'<path d="M180 640L330 520L470 500L560 455L720 448L790 478L880 490L960 560L1010 640Z" fill="#14202c"/>'
    s += f'<path d="M330 520L470 500L560 455L720 448L790 478L880 490L780 500L700 470L575 478L480 520Z" fill="#4c8a3a"/>'
    for i in range(70):
        x = rng.uniform(480, 860); y = 452 + abs(x - 650) * .17 + rng.uniform(-3, 10)
        s += f'<path d="M{x:.0f} {y:.0f}l4 -{rng.uniform(8,20):.0f}l4 {rng.uniform(8,20):.0f}z" fill="{rng.choice(["#6fb04a","#3f7a34","#8cc653"])}"/>'
    s += hero_kid(655, 458, 1.75)
    s += '<path d="M0 0H330C300 60 250 80 265 170C275 250 240 330 290 420C310 480 330 560 300 640H0Z" fill="#0d1a24"/>'
    for i in range(420):
        x = rng.triangular(0, 520, 100); y = rng.triangular(-20, 260, 0)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rng.uniform(6,17):.0f}" ry="{rng.uniform(3,8):.0f}" transform="rotate({rng.uniform(-60,60):.0f} {x:.0f} {y:.0f})" fill="{rng.choice(["#10252b","#17383a","#0d1d25","#23504a"])}"/>'
    return w, h, s

def skybound(w=1600, h=720, v=0):
    rng = random.Random(20 + v)
    sky = [("#4fb6ee", "#d8f4ff"), ("#6a8fe6", "#ffd9c2"), ("#23376f", "#6fb7d9")][v]
    s = f'<defs>{grad("sky", [(0, sky[0]), (1, sky[1])])}</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>'
    for i in range(6): s += cloud(rng.uniform(0, w), rng.uniform(140, 520), rng.uniform(.8, 1.8), .8)
    s += ridge(rng, w, h, 560, 60, '#7fbcd6', 100, .8)
    for x, y, wd in [(700, 250, 200), (1180, 330, 260), (980, 440, 120), (430, 300, 100)]:
        s += island(x + v * 60, y, wd, '#6d8798', '#6cb35a', '#8ba3ae', fall=wd > 150)
    s += arch(60 + v * 70, 540, 310, '#3f5a63') + arch(420 + v * 40, 540, 170, '#587680')
    for x, y, wd in [(-20, 545, 640), (700 - v * 50, 575, 330), (1150, 530, 520)]:
        s += f'<rect x="{x}" y="{y}" width="{wd}" height="{h-y}" fill="#3a4a46"/><rect x="{x-6}" y="{y-14}" width="{wd+12}" height="34" rx="12" fill="#67b541"/>'
        for i in range(int(wd / 11)):
            bx = x + rng.uniform(0, wd)
            s += f'<rect x="{bx:.0f}" y="{y+rng.uniform(25,140):.0f}" width="30" height="16" fill="{rng.choice(["#4d615a","#2c3936"])}"/>'
            if i % 3 == 0: s += f'<rect x="{bx:.0f}" y="{y-26:.0f}" width="8" height="14" fill="{rng.choice(["#8fd44f","#ffe27a","#f7f7ff","#4f9a38"])}"/>'
    for x in (0, w - 80):
        for i in range(60):
            s += f'<rect x="{x+rng.uniform(-60,120):.0f}" y="{rng.uniform(-20,200):.0f}" width="46" height="30" fill="{rng.choice(["#2f6b45","#255638","#3f8450"])}"/>'
    s += hero_kid([760, 840, 520][v], [561, 561, 531][v], 1.5)
    return w, h, s

def camp(w=1200, h=675, v=0):
    rng = random.Random(7 + v)
    sky = [("#5b2a63", "#e2576a", "#ffb15c"), ("#2c2052", "#8d4a8f", "#f08a6a"), ("#101a3d", "#3b3a72", "#a45c86")][v]
    s = f'<defs>{grad("sky", [(0, sky[0]), (.55, sky[1]), (1, sky[2])])}</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>'
    s += f'<circle cx="{600-v*190}" cy="380" r="85" fill="#ffd27a"/>'
    s += ridge(rng, w, h, 440, 45, '#9b3f68', 110) + pines(rng, w, 500, 150, '#5d2652', 34) + pines(rng, w, 570, 230, '#35163d', 22, (640, 920))
    tx = 780 - v * 210
    s += f'<g stroke="#1c0c27" stroke-width="12" fill="none"><path d="M{tx-75} 600L{tx-45} 290M{tx+75} 600L{tx+45} 290M{tx-65} 520L{tx+55} 400M{tx+65} 520L{tx-55} 400"/></g>'
    s += f'<g fill="#1c0c27"><rect x="{tx-80}" y="275" width="160" height="22"/><rect x="{tx-60}" y="205" width="120" height="72"/><path d="M{tx-95} 215L{tx} 150L{tx+95} 215Z"/></g><rect x="{tx-34}" y="228" width="68" height="34" fill="#ffb45a"/>'
    s += ridge(rng, w, h, 600, 18, '#1c0c27', 80) + pines(rng, w, 700, 200, '#12081b', 16, (380, 860))
    return w, h, s

def shadow(w=1200, h=675, v=0):
    rng = random.Random(31 + v)
    s = f'<defs><radialGradient id="g" cx="{.52-v*.15}" cy=".45" r=".65"><stop offset="0" stop-color="#7ff0ff"/><stop offset=".35" stop-color="#1b8fd0"/><stop offset="1" stop-color="#061230"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#g)"/>'
    for layer, (fill, wd, n) in enumerate([('#0e5a8c', 26, 16), ('#08365f', 44, 11), ('#041631', 74, 8)]):
        for i in range(n):
            x = i * w / n + rng.uniform(-30, 40)
            if 400 < x < 760 and layer: continue
            s += f'<path d="M{x} {h}L{x+wd*.2} 0H{x+wd*.8}L{x+wd} {h}Z" fill="{fill}"/><path d="M{x+wd/2} {rng.uniform(120,320):.0f}l{rng.choice([-1,1])*90} -90" stroke="{fill}" stroke-width="14"/>'
        s += ridge(rng, w, h, 520 + layer * 55, 20, fill, 60)
    for i in range(90):
        s += f'<ellipse cx="{rng.uniform(0,w):.0f}" cy="{rng.triangular(-30,220,0):.0f}" rx="{rng.uniform(40,90):.0f}" ry="{rng.uniform(25,50):.0f}" fill="#04142c"/>'
    cx = 590 + v * 130
    s += f'<g fill="#020817"><ellipse cx="{cx}" cy="470" rx="40" ry="58"/><circle cx="{cx+12}" cy="402" r="36"/><path d="M{cx-18} 384l2 -44l26 28zM{cx+22} 368l30 -34l-2 48zM{cx-30} 490q-70 20 -80 -44q34 34 66 8zM{cx-22} 505l-30 62h22l30 -48zM{cx+14} 505l34 60h-22l-34 -46z"/></g><circle cx="{cx+28}" cy="398" r="5" fill="#bffbff"/>'
    return w, h, s

def cube(x, y, s, top, left, right):
    d = s * .5
    return (f'<g stroke="#ffffff" stroke-opacity=".8" stroke-width="3" filter="url(#glow)">'
            f'<path d="M{x} {y-d}L{x+s*.87} {y}L{x} {y+d}L{x-s*.87} {y}Z" fill="{top}"/>'
            f'<path d="M{x-s*.87} {y}L{x} {y+d}V{y+d+s}L{x-s*.87} {y+s}Z" fill="{left}"/>'
            f'<path d="M{x+s*.87} {y}L{x} {y+d}V{y+d+s}L{x+s*.87} {y+s}Z" fill="{right}"/></g>')

def cubes(w=1200, h=675, v=0):
    s = f'<defs>{grad("bg", [(0, "#150b33"), (.7, "#35146b"), (1, "#12082a")])}<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="{w}" height="{h}" fill="url(#bg)"/>'
    for i in range(-10, 21):
        s += f'<path d="M600 330L{i*120} {h}" stroke="#a45bff" stroke-opacity=".35" stroke-width="2"/>'
    for y in (440, 490, 560, 650):
        s += f'<path d="M0 {y}H{w}" stroke="#a45bff" stroke-opacity=".35" stroke-width="2"/>'
    s += cube(560 - v * 150, 330, 140, '#8af0ff', '#1b6bff', '#27b5f5')
    s += cube(780 - v * 60, 200 + v * 40, 92, '#ffa6ee', '#c21fa8', '#f048cf')
    s += '<g opacity=".5">' + cube(330 + v * 200, 190, 60, '#a86bd8', '#4c2380', '#7438ad') + cube(960, 390, 42, '#a86bd8', '#4c2380', '#7438ad') + '</g>'
    return w, h, s

def column_ruin(x, y, s, c, dk):
    return (arch(x, y, s, c) + f'<rect x="{x+s*.7}" y="{y-s}" width="{s*.2}" height="{s}" fill="{dk}"/>'
            f'<rect x="{x+s*1.05}" y="{y-s*.65}" width="{s*.2}" height="{s*.65}" fill="{c}"/><rect x="{x+s*1.0}" y="{y-s*.72}" width="{s*.3}" height="{s*.09}" fill="{dk}"/>')

def desert(w=1200, h=675, v=0):
    rng = random.Random(55 + v)
    sky = [("#6aa8d8", "#ffe0a3"), ("#c4678a", "#ffc27a"), ("#2d4a7c", "#c9a28b")][v]
    s = f'<defs>{grad("sky", [(0, sky[0]), (.75, sky[1])])}</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>'
    s += f'<circle cx="{610+v*120}" cy="350" r="58" fill="#fff3c4"/>' + cloud(240, 190, 1.2, .6) + cloud(930, 150, 1, .6)
    s += ridge(rng, w, h, 400, 40, '#d99a62', 130)
    s += column_ruin(150 + v * 50, 480, 190, '#b9713f', '#8a4c2c') + column_ruin(790 - v * 40, 465, 220, '#c47e47', '#8a4c2c')
    s += column_ruin(500, 425, 70, '#c98c58', '#a2663a')
    s += f'<path d="M0 480Q300 420 620 500T1200 470V{h}H0Z" fill="#e0a25c"/><path d="M0 590Q360 500 700 590T1200 560V{h}H0Z" fill="#a9653a"/>'
    for i in range(18):
        s += f'<rect x="{rng.uniform(0,w):.0f}" y="{rng.uniform(530,650):.0f}" width="{rng.uniform(20,70):.0f}" height="{rng.uniform(10,26):.0f}" rx="4" fill="#7a4228"/>'
    return w, h, s

def dusk(w=1200, h=600, v=0):
    rng = random.Random(90)
    s = f'<defs>{grad("sky", [(0, "#7a3b9e"), (.45, "#d4619a"), (.75, "#ff9b6b"), (1, "#ffb870")])}</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>'
    s += '<circle cx="870" cy="260" r="52" fill="#ffdd75"/>' + ridge(rng, w, h, 330, 35, '#8d4290', 100) + pines(rng, w, 380, 120, '#58277a', 36, (330, 960))
    s += pines(rng, 320, 460, 340, '#321553', 5) + f'<g transform="translate(940,0)">{pines(rng, 280, 470, 330, "#321553", 5)}</g>'
    s += f'<path d="M0 330Q260 330 520 400T1200 470V{h}H0Z" fill="#24103f"/>' + hero_kid(480, 392, 1.35).replace('#e5ab86', '#24103f').replace('#d93a42', '#24103f').replace('#c8323c', '#24103f').replace('#6b5036', '#24103f').replace('#35405c', '#24103f').replace('#232a3f', '#24103f').replace('#1d1a2b', '#24103f')
    return w, h, s

def fallback(w=960, h=540, v=0):
    s = f'<rect width="{w}" height="{h}" fill="#1b1e2c"/><g fill="none" stroke="#8B3DFF" stroke-width="12" stroke-linejoin="round"><rect x="360" y="210" width="240" height="130" rx="60"/><path d="M420 250v50M395 275h50"/></g><circle cx="535" cy="260" r="11" fill="#B66BFF"/><circle cx="560" cy="290" r="11" fill="#B66BFF"/><text x="480" y="400" fill="#a7abbd" font-family="sans-serif" font-size="30" text-anchor="middle">Image coming soon</text>'
    return w, h, s

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(); page = browser.new_page()
        def save(scene, path, pixel=0, size=None):
            w, h, body = scene
            page.set_viewport_size({'width': w, 'height': h})
            page.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{body}</svg>')
            im = Image.open(io.BytesIO(page.screenshot())).convert('RGB')
            if pixel: im = im.resize((w // pixel, h // pixel), Image.BOX).resize((w, h), Image.NEAREST)
            if size: im = im.resize(size, Image.LANCZOS)
            path = ROOT / path; path.parent.mkdir(parents=True, exist_ok=True)
            if path.suffix == '.png': im.save(path, optimize=True)
            else: im.save(path, quality=82, method=6)

        save(hero(), 'banners/hero.webp')
        save(dusk(), 'banners/explore.webp', size=(960, 480))
        save(fallback(), 'placeholders/fallback.webp')
        for slug, fn, px in [('skybound-adventures', skybound, 4), ('the-last-camp', camp, 0), ('shadow-drift', shadow, 0), ('cube-logic', cubes, 0), ('ruins-explorer', desert, 0)]:
            cover = fn(1200, 675) if fn is not skybound else skybound(1280, 720)
            save(cover, f'games/{slug}/cover.webp', pixel=px, size=(960, 540))
            for v in range(3):
                if fn is skybound: save(skybound(v=v), f'screenshots/{slug}/screenshot-{v+1}.webp', pixel=px, size=(1280, 576))
                else: save(fn(1200, 675, v), f'screenshots/{slug}/screenshot-{v+1}.webp', size=(1280, 720))
        save(camp(1200, 630), 'banners/og-default.png')
        browser.close()

if __name__ == '__main__': main()
