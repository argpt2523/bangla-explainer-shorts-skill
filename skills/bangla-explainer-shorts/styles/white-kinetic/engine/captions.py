"""Subtitle choice for this design. On: the spoken words appear as large kinetic text in the upper third (that text is
the subtitle; there is no second caption bar). Off: no spoken words on screen and each scene is centred in the frame."""
import os
from kit import *

SUBS = subtitles(os.environ.get('PROMO_HOME', '/tmp/promo'))


def phase(L, line, rows, bold=()):
    """rows of word indexes of SRT line `line` shown together, from the first word's start; bold indexes are larger."""
    return (L[line][rows[0][0]]['t0'] - .08, line, rows, set(bold))


def kinetic(img, t, L, phases):
    if not SUBS:
        return
    cur = None
    for p in phases:
        if t >= p[0]:
            cur = p
    if not cur:
        return
    at0, line, rows, bold = cur
    y = 250
    for row in rows:
        items = []
        for k in row:
            w = L[line][k]['w'].rstrip(',\u0964')
            size, wt = (86, 700) if k in bold else (64, 500)
            items.append((w, size, wt, L[line][k]['t0']))
        big = max(s for _, s, _, _ in items)
        y += int(big * 1.22)
        total = sum(width(w, s, wt) for w, s, wt, _ in items) + 18 * (len(items) - 1)
        x = W / 2 - total / 2
        for w, s, wt, at in items:
            p = ease((t - at + .1) / .24) if not (line == 1 and row is rows[0]) else max(.55, ease((t - at + .1) / .24))
            fill = tuple(int(a + (b - a) * p) for a, b in zip(FAINT, INK))
            text(img, x, y + (1 - p) * s * .45, w, s, wt, fill, alpha=p)
            x += width(w, s, wt) + 18


def place(img, extent, dy_with_subtitles=0):
    """Position a finished scene. extent = (top, bottom) of its content, used when there is no subtitle."""
    if SUBS:
        if not dy_with_subtitles:
            return img
        out = canvas()
        out.paste(img, (0, dy_with_subtitles))
        return out
    mid = (extent[0] + extent[1]) / 2
    k = max(1.0, min(1.04, 1560 / max(1, extent[1] - extent[0])))
    out = canvas()
    big = img.resize((int(W * k), int(H * k)), Image.BICUBIC)
    out.paste(big, (int(W / 2 - W / 2 * k), int(940 - mid * k)))
    return out
