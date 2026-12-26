import io, math, os, random, re
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'engine'))
from options import subtitles

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
BG, INK, SOFT, FAINT, CARD = (242, 242, 242), (22, 22, 24), (112, 112, 118), (178, 178, 184), (255, 255, 255)
ACCENT, CLAY = (13, 133, 120), (217, 119, 87)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 4


def back(x):
    x = clamp(x) - 1
    return 1 + 2.4 * x ** 3 + 1.4 * x ** 2


@lru_cache(maxsize=None)
def font(size, weight=500, bengali=False):
    name = f'hind-siliguri-bengali-{min(weight, 700)}' if bengali else f'inter-latin-{ {600: 700}.get(weight, weight) }'
    return ImageFont.truetype(f'{HERE}/fonts/{name}-normal.woff2', int(size), layout_engine=ImageFont.Layout.RAQM)


RUN = re.compile(r'([\u0964\u0980-\u09FF\u200c\u200d]+(?: [\u0964\u0980-\u09FF\u200c\u200d]+)*)')


def runs(text, size, weight):
    return [(s, font(size, weight, bool(RUN.fullmatch(s)))) for s in RUN.split(text) if s]


def width(text, size, weight=500):
    return sum(f.getlength(s) for s, f in runs(text, size, weight))


def text(img, x, y, s, size, weight=500, fill=INK, anchor='l', alpha=1.0):
    if alpha <= 0 or not s:
        return
    w = width(s, size, weight)
    x -= w / 2 if anchor == 'm' else w if anchor == 'r' else 0
    layer = img if alpha >= 1 else Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for part, f in runs(s, size, weight):
        d.text((x, y), part, font=f, fill=fill + (int(255 * min(alpha, 1)),), anchor='ls')
        x += f.getlength(part)
    if layer is not img:
        img.alpha_composite(layer)


def words(img, y, items, t=99.0, step=0.12, cx=W / 2, gap=0.26):
    """One centred line of (word, size, weight) items; each word rises and darkens as t passes it."""
    total = sum(width(w, s, wt) for w, s, wt in items) + sum(s * gap for _, s, _ in items[:-1])
    x = cx - total / 2
    for i, (w, s, wt) in enumerate(items):
        p = ease((t - i * step) / 0.22)
        fill = tuple(int(a + (b - a) * p) for a, b in zip(FAINT, INK))
        text(img, x, y + (1 - p) * s * 0.35, w, s, wt, fill, alpha=p)
        x += width(w, s, wt) + s * gap


def canvas(color=BG):
    return Image.new('RGBA', (W, H), color + (255,))


def grid(img, cx, cy, r=440, step=72):
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for gx in range(int(cx - r), int(cx + r) + 1, step):
        for gy in range(int(cy - r), int(cy + r) + 1, step):
            k = 1 - math.hypot(gx - cx, gy - cy) / r
            if k > 0:
                a = int(150 * min(1, k * 1.8))
                d.line((gx - 6, gy, gx + 6, gy), fill=(150, 150, 156, a), width=2)
                d.line((gx, gy - 6, gx, gy + 6), fill=(150, 150, 156, a), width=2)
                d.line((gx, gy, gx + step, gy), fill=(150, 150, 156, a // 4), width=1)
                d.line((gx, gy, gx, gy + step), fill=(150, 150, 156, a // 4), width=1)
    img.alpha_composite(layer)


def shadow(img, box, radius, alpha=70, dx=30, dy=42, blur=38):
    x0, y0, x1, y1 = [int(v) for v in box]
    m = blur * 3
    mask = Image.new('L', (x1 - x0 + 2 * m, y1 - y0 + 2 * m), 0)
    ImageDraw.Draw(mask).rounded_rectangle((m, m, m + x1 - x0, m + y1 - y0), radius, fill=alpha)
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    layer = Image.new('RGBA', mask.size, (0, 0, 0, 0))
    layer.putalpha(mask)
    img.alpha_composite(layer, (max(0, x0 - m + dx), max(0, y0 - m + dy)),
                        (max(0, m - x0 - dx), max(0, m - y0 - dy)))


def card(img, box, radius=36, fill=CARD, outline=None, **sh):
    shadow(img, box, radius, **sh)
    ImageDraw.Draw(img).rounded_rectangle(box, radius, fill=fill, outline=outline, width=2)


def pill(img, cx, cy, s, size=64, fill=INK, color=(255, 255, 255), weight=800, padx=44):
    w, h = width(s, size, weight) + padx * 2, size * 1.62
    card(img, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 26, fill, alpha=90, dx=14, dy=26, blur=22)
    text(img, cx, cy + size * 0.36, s, size, weight, color, 'm')


def svg_icon(name, size, color=INK):
    import cairosvg
    src = open(f'{HERE}/icons/{name}.svg').read().replace('<svg ', '<svg fill="#%02x%02x%02x" ' % color, 1)
    png = cairosvg.svg2png(bytestring=src.encode(), output_width=int(size), output_height=int(size))
    return Image.open(io.BytesIO(png)).convert('RGBA')


def paste(img, sprite, cx, cy):
    img.alpha_composite(sprite, (int(cx - sprite.width / 2), int(cy - sprite.height / 2)))


def disc(img, cx, cy, r, icon=None, color=INK, scale=0.56):
    card(img, (cx - r, cy - r, cx + r, cy + r), r, alpha=60, dx=14, dy=22, blur=22)
    if icon:
        paste(img, svg_icon(icon, r * 2 * scale, color), cx, cy)


def glyph(d, kind, cx, cy, s, color=INK):
    """Hand-drawn line icons."""
    w = max(3, int(s * 0.11))
    h = s / 2
    if kind == 'search':
        d.ellipse((cx - h * .8, cy - h * .8, cx + h * .4, cy + h * .4), outline=color, width=w)
        d.line((cx + h * .3, cy + h * .3, cx + h * .85, cy + h * .85), fill=color, width=w)
    elif kind == 'doc':
        d.rounded_rectangle((cx - h * .7, cy - h, cx + h * .7, cy + h), s * .14, outline=color, width=w)
        for k in (-.4, 0, .4):
            d.line((cx - h * .35, cy + h * k, cx + h * .35, cy + h * k), fill=color, width=w)
    elif kind == 'mic':
        d.rounded_rectangle((cx - h * .35, cy - h, cx + h * .35, cy + h * .2), h * .35, fill=color)
        d.arc((cx - h * .65, cy - h * .5, cx + h * .65, cy + h * .6), 0, 180, fill=color, width=w)
        d.line((cx, cy + h * .6, cx, cy + h), fill=color, width=w)
    elif kind == 'pen':
        d.line((cx - h * .75, cy + h * .75, cx + h * .65, cy - h * .65), fill=color, width=w * 2)
        d.polygon([(cx - h, cy + h), (cx - h * .9, cy + h * .5), (cx - h * .5, cy + h * .9)], fill=color)
    elif kind == 'cc':
        d.rounded_rectangle((cx - h, cy - h * .7, cx + h, cy + h * .7), s * .18, fill=color)
        for ox in (-.42, .34):
            d.arc((cx + h * (ox - .3), cy - h * .3, cx + h * (ox + .3), cy + h * .3), 50, 310, fill=CARD, width=w)
    elif kind == 'wave':
        for i, k in enumerate((.35, .7, 1, .55, .8, .3)):
            x = cx - h + i * s / 5
            d.line((x, cy - h * k, x, cy + h * k), fill=color, width=w)
    elif kind == 'check':
        d.ellipse((cx - h, cy - h, cx + h, cy + h), fill=color)
        d.line([(cx - h * .45, cy), (cx - h * .1, cy + h * .35), (cx + h * .48, cy - h * .34)], fill=CARD, width=w, joint='curve')
    elif kind == 'cross':
        d.ellipse((cx - h, cy - h, cx + h, cy + h), fill=color)
        d.line((cx - h * .35, cy - h * .35, cx + h * .35, cy + h * .35), fill=CARD, width=w)
        d.line((cx - h * .35, cy + h * .35, cx + h * .35, cy - h * .35), fill=CARD, width=w)
    elif kind == 'spark':
        pts = []
        for i in range(8):
            rr = h if i % 2 == 0 else h * .28
            a = i * math.pi / 4 - math.pi / 2
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=color)


def shatter(img, box, p=1.0, seed=7, n=15):
    """Radial glass shatter of a region already drawn on img; p 0..1 pushes the shards apart."""
    x0, y0, x1, y1 = [int(v) for v in box]
    src = img.crop((x0, y0, x1, y1))
    w, h = src.size
    ImageDraw.Draw(img).rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), fill=BG)
    rnd = random.Random(seed)
    c = (w * .52, h * .44)
    ang = sorted((i + rnd.uniform(-.3, .3)) * 2 * math.pi / n for i in range(n))
    far = w + h
    for i in range(n):
        a, b = ang[i], ang[(i + 1) % n] + (2 * math.pi if i == n - 1 else 0)
        mid = (a + b) / 2
        ring = rnd.uniform(.20, .34) * w
        inner = [c, (c[0] + ring * math.cos(a), c[1] + ring * math.sin(a)), (c[0] + ring * math.cos(b), c[1] + ring * math.sin(b))]
        outer = [inner[1], (c[0] + far * math.cos(a), c[1] + far * math.sin(a)), (c[0] + far * math.cos(b), c[1] + far * math.sin(b)), inner[2]]
        for poly, push in ((inner, 8), (outer, 24)):
            mask = Image.new('L', (w, h), 0)
            ImageDraw.Draw(mask).polygon(poly, fill=255)
            piece = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            piece.paste(src, (0, 0), mask)
            ImageDraw.Draw(piece).line(poly + [poly[0]], fill=(150, 150, 156, 255), width=2)
            piece.putalpha(ImageChops.multiply(piece.getchannel('A'), mask))
            dx, dy = int(push * p * math.cos(mid)), int(push * p * math.sin(mid))
            tint = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            tint.putalpha(piece.getchannel('A').point(lambda v: v * 60 // 255))
            img.alpha_composite(tint, (x0 + dx + 6, y0 + dy + 10))
            img.alpha_composite(piece, (x0 + dx, y0 + dy))


def blur_flash(img, p):
    """Transition: whole-frame blur with a soft vignette, p 0..1 peaks at 0.5."""
    k = math.sin(math.pi * clamp(p))
    if k <= 0:
        return img
    out = img.filter(ImageFilter.GaussianBlur(26 * k))
    v = Image.new('L', (108, 192), 0)
    d = ImageDraw.Draw(v)
    d.rectangle((0, 0, 108, 192), fill=int(60 * k))
    d.ellipse((-6, 20, 114, 172), fill=0)
    v = v.filter(ImageFilter.GaussianBlur(18)).resize(img.size)
    dark = Image.new('RGBA', img.size, (0, 0, 0, 0))
    dark.putalpha(v)
    out.alpha_composite(dark)
    return out


@lru_cache(maxsize=1)
def _mac_cursor():
    k = 8
    pts = [(1, 1), (1, 17.6), (4.9, 13.9), (7.5, 20), (10.6, 18.7), (8, 12.8), (13.3, 12.8)]
    poly = [((x + 3) * k, (y + 3) * k) for x, y in pts]
    size = (20 * k, 27 * k)
    out = Image.new('RGBA', size, (0, 0, 0, 0))
    sh = Image.new('L', size, 0)
    ImageDraw.Draw(sh).polygon([(x + 6, y + 10) for x, y in poly], fill=90)
    out.putalpha(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(out)
    d.line(poly + [poly[0], poly[1]], fill=(255, 255, 255, 255), width=int(2.6 * k), joint='curve')
    d.polygon(poly, fill=(0, 0, 0, 255))
    return out.resize((size[0] * 5 // 8, size[1] * 5 // 8), Image.LANCZOS)


def mac_click(img, t, start, at, frm, to):
    """macOS arrow cursor glides from frm to to between start and at, then clicks. Cue 'mouseclick1' at `at`."""
    if t < start:
        return
    u = clamp((t - start) / max(0.01, at - start - 0.08))
    u = u * u * (3 - 2 * u)
    x = frm[0] + (to[0] - frm[0]) * u
    y = frm[1] + (to[1] - frm[1]) * u - 90 * math.sin(math.pi * u)
    r = clamp((t - at) / 0.35)
    if 0 < r < 1:
        ring = Image.new('RGBA', img.size, (0, 0, 0, 0))
        R = 26 + 74 * ease(r)
        ImageDraw.Draw(ring).ellipse((to[0] - R, to[1] - R, to[0] + R, to[1] + R), outline=(60, 60, 66, int(170 * (1 - r))), width=7)
        img.alpha_composite(ring)
    sprite = _mac_cursor()
    s = 1 - 0.16 * max(0, 1 - abs(t - at) / 0.1)
    if s < 1:
        sprite = sprite.resize((int(sprite.width * s), int(sprite.height * s)), Image.BICUBIC)
    img.alpha_composite(sprite, (int(x - 20 * s), int(y - 20 * s)))
