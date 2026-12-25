"""Animated prompt box: type a slash command, pick the skill, type the request, press send.

frame(t) returns a 1080x1920 RGBA image; DUR is the full length. EVENTS lists (time, kind) for sound cues."""
from PIL import Image, ImageDraw
from kit import *

SKILL = 'bangla-explainer-shorts'
TYPED = '/bangla'
ASK = 'বিমানের জানালা গোল কেন, একটা শর্ট বানাও'
T_TYPE, CPS1 = 0.6, 9
T_MENU = T_TYPE + 1 / CPS1
T_PICK = T_TYPE + len(TYPED) / CPS1 + 0.75
T_ASK, CPS2 = T_PICK + 0.55, 17
T_SEND = T_ASK + len(ASK) / CPS2 + 0.95
DUR = T_SEND + 1.2
MENU = [(SKILL, 'বাংলা এক্সপ্লেইনার শর্টস বানায়'), ('brand-guidelines', 'ব্র্যান্ডের রং আর ফন্ট'), ('pdf', 'পিডিএফ পড়া আর বানানো')]


def clusters(s):
    out = []
    for ch in s:
        joins = out and ('\u09be' <= ch <= '\u09cd' or ch in '\u0981\u0982\u0983\u09d7\u09bc' or out[-1].endswith('\u09cd'))
        if joins:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def key_events(s, start, cps):
    out, n = [], 0
    for c in clusters(s):
        out.append((start + n / cps, 'keyboard-space-soft' if c == ' ' else ('keyboard-letter-soft', 'keyboard-letter-medium', 'keyboard-letter-firm')[len(out) % 3]))
        n += len(c)
    return out


def typed(s, t, start, cps):
    n = int(clamp((t - start) * cps, 0, len(s)))
    out = ''
    for c in clusters(s):
        if len(out) + len(c) > n:
            break
        out += c
    return out


def wrap(s, size, maxw):
    lines = ['']
    for w in s.split(' '):
        trial = (lines[-1] + ' ' + w).strip()
        if lines[-1] and width(trial, size) > maxw:
            lines.append(w)
        else:
            lines[-1] = trial
    return lines


EVENTS = (key_events(TYPED, T_TYPE, CPS1) + [(T_MENU, 'pop-medium-in'), (T_PICK, 'click-button-medium')]
          + key_events(ASK, T_ASK, CPS2) + [(T_SEND, 'click-mouse-firm'), (T_SEND + 0.2, 'whoosh-fast-soft')])


HEAD = True


def frame(t):
    img = canvas()
    zoom = ease((t - T_PICK) / 0.8)
    grid(img, W / 2, 760, 520)
    paste(img, svg_icon('claude', 96, CLAY), W / 2, 520)
    if HEAD:
        words(img, 660, [('আজ', 52, 500), ('কী', 52, 500), ('বানাবেন?', 58, 800)], t)

    picked = t >= T_PICK
    ask = typed(ASK, t, T_ASK, CPS2)
    lines = wrap(ask, 44, 800) if ask else []
    x0, x1 = 70, 1010
    height = 300 + max(0, len(lines) - 1) * 66 + (84 if picked else 0)
    y0 = 800
    y1 = y0 + height
    card(img, (x0, y0, x1, y1), 46, outline=(226, 226, 230), alpha=64)
    d = ImageDraw.Draw(img)
    y = y0 + 90
    if picked:
        s = back((t - T_PICK) / 0.3)
        label = '/' + SKILL
        w = (width(label, 36, 700) + 108) * s
        d.rounded_rectangle((x0 + 44, y - 46, x0 + 44 + w, y + 22), 20, fill=(251, 237, 231))
        if s > 0.7:
            glyph(d, 'spark', x0 + 80, y - 12, 30, CLAY)
            text(img, x0 + 112, y, label, 36, 700, (160, 72, 44))
        y += 94
    if not picked:
        cur = typed(TYPED, t, T_TYPE, CPS1)
        if cur:
            text(img, x0 + 50, y, cur, 46, 500)
        else:
            text(img, x0 + 50, y, 'লিখুন, অথবা / চাপুন', 44, 400, FAINT)
        cx = x0 + 52 + width(cur, 46)
    else:
        for i, line in enumerate(lines):
            text(img, x0 + 50, y + i * 66, line, 44, 500)
        if not lines:
            text(img, x0 + 50, y, 'টপিক লিখুন…', 44, 400, FAINT)
        cx = x0 + 52 + (width(lines[-1], 44) if lines else 0)
        y += max(0, len(lines) - 1) * 66
    if t < T_SEND and int(t * 2.2) % 2 == 0:
        d.line((cx, y - 40, cx, y + 10), fill=INK, width=4)

    by = y1 - 76
    d.ellipse((x0 + 40, by - 34, x0 + 108, by + 34), outline=(214, 214, 220), width=3)
    d.line((x0 + 60, by, x0 + 88, by), fill=SOFT, width=4)
    d.line((x0 + 74, by - 14, x0 + 74, by + 14), fill=SOFT, width=4)
    press = 1 - 0.14 * max(0, 1 - abs(t - T_SEND - 0.08) / 0.12)
    r = 40 * press
    on = bool(ask) or (not picked and t > T_TYPE)
    sx = x1 - 84
    d.ellipse((sx - r, by - r, sx + r, by + r), fill=CLAY if on else (232, 196, 184))
    d.line((sx, by + 18, sx, by - 18), fill=CARD, width=6)
    d.line([(sx - 16, by - 3), (sx, by - 19), (sx + 16, by - 3)], fill=CARD, width=6, joint='curve')

    if T_MENU <= t < T_PICK + 0.12:
        p = back((t - T_MENU) / 0.3)
        my = y1 + 30 + (1 - p) * 40
        card(img, (x0, my, x1, my + 396), 40, outline=(226, 226, 230), alpha=60)
        d = ImageDraw.Draw(img)
        hot = ease((t - T_PICK + 0.45) / 0.2)
        for i, (name, sub) in enumerate(MENU):
            ry = my + 24 + i * 118
            if i == 0:
                base = tuple(int(a + (b - a) * hot) for a, b in zip((246, 246, 248), (251, 237, 231)))
                d.rounded_rectangle((x0 + 20, ry, x1 - 20, ry + 112), 24, fill=base)
            glyph(d, 'spark' if i == 0 else 'doc', x0 + 76, ry + 56, 36, CLAY if i == 0 else FAINT)
            text(img, x0 + 130, ry + 50, '/' + name, 38, 700 if i == 0 else 500, INK if i == 0 else SOFT)
            text(img, x0 + 130, ry + 94, sub, 30, 400, SOFT)

    if HEAD and picked and t < T_SEND + 0.2:
        words(img, y1 + 130, [('স্কিল', 46, 800), ('বেছে', 40, 500), ('নিন', 40, 500)], t - T_PICK - 0.1)
    if HEAD and t >= T_SEND + 0.25:
        words(img, y1 + 140, [('ব্যস,', 56, 500), ('কাজ', 66, 800), ('শুরু', 66, 800)], t - T_SEND - 0.25)
    mac_click(img, t, T_SEND - 0.85, T_SEND, (700, y1 + 420), (sx + 4, by + 6))
    k = 1 + 0.05 * zoom
    if k > 1:
        cw, ch = W / k, H / k
        left, top = (W - cw) / 2, clamp((y0 + y1) / 2 - ch / 2, 0, H - ch)
        img = img.resize((W, H), Image.BICUBIC, box=(left, top, left + cw, top + ch))
    return img


if __name__ == '__main__':
    import subprocess, sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'prompt_box.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30',
                          '-i', '-', '-pix_fmt', 'yuv420p', '-crf', '18', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * 30)):
        p.stdin.write(frame(i / 30).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg failed')
