"""Layered motion scenes: draw each element once, then animate the cached sprite."""
import math
from PIL import Image, ImageDraw, ImageFilter
from kit import *


class Scene:
    def __init__(self, dur=2.4, grid_at=(540, 960)):
        self.dur, self.layers, self.sfx, self.dyn, self.back = dur, [], [], [], []
        self.base = canvas()
        grid(self.base, *grid_at, 560)

    def add(self, at, mode, draw, sound=None, gain=-10, float_=True):
        sprite = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        draw(sprite, ImageDraw.Draw(sprite))
        box = sprite.getbbox()
        self.layers.append((sprite.crop(box), box, at, mode, float_))
        if sound:
            self.sfx.append((at, sound, gain))

    def extent(self, t):
        """(top, bottom) of what add() has put on screen by scene time t, growing smoothly as things arrive."""
        order = sorted(self.layers, key=lambda x: x[2])
        top, bottom = order[0][1][1], order[0][1][3]
        for _, b, at, *_ in order[1:]:
            w = ease((t - at + .1) / .5)
            top += (min(top, b[1]) - top) * w
            bottom += (max(bottom, b[3]) - bottom) * w
        return top, bottom

    def live(self, fn):
        self.dyn.append(fn)

    def cue(self, at, sound, gain=-10):
        self.sfx.append((at, sound, gain))

    def frame(self, t):
        img = self.base.copy()
        for fn in self.back:
            fn(img, ImageDraw.Draw(img), t)
        for i, (sprite, box, at, mode, float_) in enumerate(self.layers):
            if t < at:
                continue
            p = (t - at) / 0.45
            e = ease(p)
            cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
            sx = sy = 1.0
            alpha = clamp((t - at) / 0.18)
            if mode == 'rise':
                cy += (1 - e) * 90
            elif mode == 'down':
                cy -= (1 - back(p)) * 220
            elif mode == 'left':
                cx -= (1 - back(p)) * 420
            elif mode == 'right':
                cx += (1 - back(p)) * 420
            elif mode == 'pop':
                sx = sy = max(0.05, 0.4 + 0.6 * back(p))
            elif mode == 'flip':
                sx = max(0.04, back(p))
            if float_ and p > 1:
                cy += 5 * math.sin((t - at) * 2.2 + i)
            s = sprite
            if mode == 'wipe' and e < 1:
                s = s.crop((0, 0, max(1, int(s.width * e)), s.height))
                cx = box[0] + s.width / 2
            if (sx, sy) != (1.0, 1.0):
                s = s.resize((max(1, int(s.width * sx)), max(1, int(s.height * sy))), Image.BICUBIC)
            if alpha < 1:
                s = s.copy()
                s.putalpha(s.getchannel('A').point(lambda v: int(v * alpha)))
            x, y = int(cx - s.width / 2), int(cy - s.height / 2)
            img.alpha_composite(s, (max(0, x), max(0, y)), (max(0, -x), max(0, -y))) if x < W and y < H else None
        for fn in self.dyn:
            fn(img, ImageDraw.Draw(img), t)
        k = 1 + 0.035 * t / self.dur
        cw, ch = W / k, H / k
        return img.resize((W, H), Image.BICUBIC, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))


def push(a, b, p):
    """Transition: the next scene pushes the last one out, with motion blur at full speed."""
    e = 1 - (1 - p) ** 3 if p > .5 else 4 * p ** 3
    e = clamp(e)
    out = canvas()
    off = int(W * e)
    out.paste(a, (-off, 0))
    out.paste(b, (W - off, 0))
    k = math.sin(math.pi * clamp(p))
    if k > .25:
        small = out.resize((int(W / (1 + 7 * k)), H), Image.BILINEAR)
        out = small.resize((W, H), Image.BILINEAR)
    return out
