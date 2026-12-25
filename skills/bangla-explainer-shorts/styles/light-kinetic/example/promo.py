"""A complete 52 s reel as code, timed to one voice over. Copy it and rewrite the scenes for your product."""
import json, math, os, subprocess, sys
sys.dont_write_bytecode = True
H_ = os.environ.get('PROMO_HOME', '/tmp/promo')
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')]
from PIL import Image, ImageDraw, ImageFilter
from kit import *
from motion import Scene, push
import prompt_box as pb
import sound

CUT = 0.0
FPS, DUR = 30, 52.2 - CUT
WORDS = json.load(open(H_ + '/words.json'))['words']
L = {}
for w in WORDS:
    L.setdefault(w['line'] + 1, []).append(w)


def T(n, k):
    return L[n][k]['t0']


WHITE, RED, GREEN, BLUE, AMBER, LINE = (255, 255, 255), (222, 72, 62), ACCENT, (46, 110, 214), (240, 164, 40), (228, 228, 232)
CUES = []


def cue(t, name, g=-9):
    CUES.append((t, name, g))


def scene(start, end, grid_at=(540, 1050)):
    s = Scene(end - start, grid_at)
    s.t0 = start
    return s


def add(s, at, mode, draw, sound=None, gain=-10, fl=True):
    s.add(max(0.0, at - s.t0), mode, draw, None, gain, fl)
    if sound:
        cue(at, sound, gain)


def card_add(s, at, mode, xy, sound=None, gain=-10, fill=CARD, r=40, inner=None, fl=True):
    def draw(im, d):
        card(im, xy, r, fill)
        if inner:
            inner(im, ImageDraw.Draw(im))
    add(s, at, mode, draw, sound, gain, fl)


def live(s, fn):
    s.live(lambda im, d, lt: fn(im, d, lt + s.t0))


def typekeys(s, start, cps):
    for at, name in pb.key_events(s, start, cps):
        cue(at, name, -9)


# ---------- 1 hook
def slide_art(im, d, x0, y0, x1, y1):
    w = x1 - x0
    card(im, (x0, y0, x1, y1), int(w * .05))
    d = ImageDraw.Draw(im)
    text(im, (x0 + x1) / 2, y0 + w * .15, 'আজকের বিষয়', int(w * .075), 700, SOFT, 'm')
    for i in range(3):
        y = y0 + w * (.27 + i * .105)
        d.ellipse((x0 + w * .1, y - w * .014, x0 + w * .128, y + w * .014), fill=FAINT)
        d.rounded_rectangle((x0 + w * .17, y - w * .02, x1 - w * (.12 + i * .1), y + w * .02), int(w * .02), fill=(222, 222, 226))
    d.rounded_rectangle((x0 + w * .1, y1 - w * .28, x1 - w * .1, y1 - w * .08), int(w * .03), fill=(232, 232, 236))


s1 = scene(0, 3.85)
add(s1, 0.0, 'pop', lambda im, d: slide_art(im, d, 160, 760, 920, 1400), 'whoosh-fast-medium', -7, False)
add(s1, T(1, 0), 'pop', lambda im, d: disc(im, 880, 780, 96, 'claude', CLAY), 'pop-large-in', -7)


def play(im, d):
    d.ellipse((470, 1190, 610, 1330), fill=INK)
    d.polygon([(522, 1222), (522, 1298), (584, 1260)], fill=WHITE)


add(s1, T(1, 2), 'pop', play, 'click-button-medium', -8, False)
add(s1, T(1, 5), 'wipe', lambda im, d: d.line((170, 770, 910, 1390), fill=RED + (200,), width=14), 'swish-medium', -10, False)
add(s1, T(1, 5) + .2, 'wipe', lambda im, d: d.line((170, 1390, 910, 770), fill=RED + (200,), width=14), 'swish-soft', -10, False)
add(s1, T(1, 8) - .05, 'down', lambda im, d: pill(im, 540, 1090, 'স্লপি!', 150, RED, padx=70), 'impactSoft_heavy_001', -6)
cue(T(1, 8), 'foley-glass-touch', -10)

# ---------- 2 same slide, same sound
s2 = scene(3.85, 8.9)
for i, x in enumerate((70, 390, 710)):
    add(s2, T(2, 1) + i * .16, 'down', lambda im, d, x=x: slide_art(im, d, x, 720, x + 300, 1040), 'bookFlip%d' % (i + 1), -6)


def flat(im, d):
    card(im, (70, 1140, 1010, 1400), 44)
    d = ImageDraw.Draw(im)
    for k in range(36):
        x = 130 + k * 23.5
        h = 62 if k % 4 < 2 else 24
        d.line((x, 1270 - h, x, 1270 + h), fill=FAINT, width=12)


add(s2, T(2, 5), 'rise', flat, 'whoosh-medium-soft', -10, False)
for k in range(3):
    cue(T(2, 6) + k * .2, 'tone-step-1', -13)
add(s2, T(2, 10), 'pop', lambda im, d: pill(im, 540, 1490, 'AI দিয়ে বানানো', 56, INK), 'click-snap-firm', -6)


def crack(im, d, t):
    p = ease((t - T(2, 11)) / 0.3)
    if t >= T(2, 11):
        shatter(im, (40, 690, 1040, 1440), p, seed=11, n=17)


live(s2, crack)
cue(T(2, 11), 'impactGlass_heavy_000', -7)
cue(T(2, 11) + .08, 'impactGlass_light_002', -8)

# ---------- 3 the skill
s3 = scene(8.9, 12.95)


def stem(im, d, t):
    p = ease((t - T(3, 3)) / 0.5)
    if p > 0:
        d.line((540, 1400, 540, 1400 - 340 * p), fill=(130, 130, 136), width=7)


s3.back.append(lambda im, d, lt: stem(im, d, lt + s3.t0))
add(s3, T(3, 0), 'rise', lambda im, d: disc(im, 540, 1530, 200, 'github', INK, 0.62), 'whoosh-medium-medium', -8, False)
add(s3, T(3, 4), 'down', lambda im, d: disc(im, 540, 1050, 150, 'claude', CLAY), 'pop-large-in', -6)
cue(T(3, 3), 'riser-1s-soft', -12)


def tracked(im, t, s, y, size, at):
    p = ease((t - at) / 0.55)
    if t < at:
        return
    gap = (1 - p) * 40
    total = sum(width(c, size, 800) for c in s) + gap * (len(s) - 1)
    x = 540 - total / 2
    for c in s:
        if c != ' ':
            text(im, x, y, c, size, 800, tuple(int(a + (b - a) * p) for a, b in zip(FAINT, INK)), alpha=clamp((t - at) / .2))
        x += width(c, size, 800) + gap


live(s3, lambda im, d, t: (tracked(im, t, 'Bangla Explainer', 680, 104, T(3, 5)), tracked(im, t, 'Shorts', 815, 132, T(3, 5) + .35)))
cue(T(3, 5), 'swish-hard', -8)
cue(T(3, 7), 'cinematic-drum-big', -9)

# ---------- 4 prompt box
S4 = 12.95
pb.HEAD = False
pb.TYPED = '/bangla'
pb.ASK = 'আকাশ নীল কেন?'
pb.T_TYPE, pb.CPS1 = T(4, 2) - S4, 9
pb.T_MENU = pb.T_TYPE + 1 / 9
pb.T_PICK = T(4, 5) - S4
pb.T_ASK, pb.CPS2 = T(4, 7) - S4 + .02, 29
pb.T_SEND = T(4, 11) - S4 + .18
typekeys(pb.TYPED, S4 + pb.T_TYPE, pb.CPS1)
typekeys(pb.ASK, S4 + pb.T_ASK, pb.CPS2)
cue(S4 + .1, 'whoosh-fast-soft', -9)
cue(S4 + pb.T_MENU, 'pop-medium-in', -8)
cue(S4 + pb.T_PICK, 'metalClick', -5)
cue(S4 + pb.T_SEND, 'click-mouse-firm', -2)
cue(S4 + pb.T_SEND + .12, 'zip-out-medium', -10)

# ---------- 5 research
s5 = scene(17.4, 20.6)


def searchbar(im, d):
    card(im, (90, 640, 990, 790), 75)
    glyph(ImageDraw.Draw(im), 'search', 180, 715, 62)


add(s5, 17.4, 'rise', searchbar, 'whoosh-fast-soft', -10, False)
Q = 'আকাশ নীল কেন হয়'
live(s5, lambda im, d, t: text(im, 250, 732, pb.typed(Q, t, 17.55, 32), 48, 600))
typekeys(Q[:12], 17.55, 32)
for i in range(3):
    x = 90 + i * 310

    def src(im, d, x=x, i=i):
        card(im, (x, 860, x + 280, 1090), 34)
        d = ImageDraw.Draw(im)
        glyph(d, 'doc', x + 60, 930, 64, BLUE)
        text(im, x + 110, 948, 'সোর্স ' + '১২৩'[i], 36, 700)
        for k in range(3):
            d.rounded_rectangle((x + 30, 990 + k * 26, x + 250 - k * 45, 1003 + k * 26), 7, fill=LINE)
    add(s5, T(5, 1) + i * .17, ('left', 'down', 'right')[i], src, 'bookFlip%d' % (i + 1), -6)


def sheet(im, d):
    card(im, (160, 1150, 920, 1640), 44)
    text(im, 220, 1245, 'script.txt', 52, 700)


add(s5, T(5, 4) - .1, 'rise', sheet, 'bookOpen', -5, False)
LINES = ('আকাশ নীল কেন?', 'সূর্যের আলোয় অনেক রং।', 'বাতাস আলোকে ছড়ায়।', 'নীল আলো ছড়ায় বেশি।', 'সোর্স: ৩টা')
for k in range(5):
    add(s5, T(5, 4) + .1 + k * .13, 'wipe', lambda im, d, k=k: text(im, 220, 1330 + k * 62, LINES[k], 40, 700 if k == 0 else 500, INK if k < 4 else SOFT), 'keyboard-letter-soft', -12, False)
add(s5, T(5, 6), 'pop', lambda im, d: glyph(d, 'check', 920, 1170, 130, GREEN), 'notification-success-clear', -9)

# ---------- 6 gemini
s6 = scene(20.6, 27.95)


def gem(im, d):
    card(im, (70, 640, 1010, 1080), 48)
    paste(im, svg_icon('gemini', 76, BLUE), 150, 720)
    text(im, 210, 745, 'Gemini', 58, 700)
    d = ImageDraw.Draw(im)
    text(im, 120, 850, 'এই স্ক্রিপ্টটা বাংলায় পড়ে শোনাও:', 40, 600)
    text(im, 120, 912, '“আকাশ নীল কেন? …”', 38, 500, SOFT)
    d.rounded_rectangle((700, 965, 960, 1052), 43, fill=BLUE)
    text(im, 830, 1022, 'Generate', 36, 700, WHITE, 'm')


add(s6, 20.62, 'rise', gem, 'whoosh-medium-soft', -9, False)
add(s6, T(6, 4), 'pop', lambda im, d: pill(im, 870, 720, 'ফ্রি', 70, GREEN), 'pop-large-bubble', -7)


def wavefile(im, x, y, p=1.0):
    card(im, (x, y, x + 440, y + 190), 40)
    d = ImageDraw.Draw(im)
    text(im, x + 40, y + 70, 'voice.wav', 44, 700)
    for k in range(34):
        h = (8 + 36 * abs(math.sin(k * 1.7) * math.sin(k * .31 + .4)))
        col = GREEN if k < 34 * p else (204, 204, 210)
        d.line((x + 44 + k * 10.7, y + 135 - h, x + 44 + k * 10.7, y + 135 + h), fill=col, width=6)


cue(T(6, 6) - .1, 'click-mouse-medium', -3)


def wav_move(im, d, t):
    if t < T(6, 7):
        return
    p = back((t - T(6, 7)) / .4)
    q = ease((t - T(6, 11)) / .7)
    x = 90 + 230 * q
    y = 1180 + (1 - p) * 120 - 330 * q
    if t < T(6, 15) - .15:
        wavefile(im, x, y, clamp((t - T(6, 7)) / 1.0))


live(s6, wav_move)
cue(T(6, 7), 'bookPlace1', -5)
cue(T(6, 11), 'swipe-slow-soft', -8)
cue(T(6, 14), 'bookPlace2', -6)


def srt_card(im, d, t):
    if t < T(6, 15) - .15:
        return
    p = back((t - T(6, 15) + .15) / .4)
    y = 1170 + (1 - p) * 140
    card(im, (90, y, 990, y + 420), 44)
    d = ImageDraw.Draw(im)
    glyph(d, 'cc', 170, y + 80, 74)
    text(im, 240, y + 98, 'voice.srt', 50, 700)
    for k, (stamp, s) in enumerate((('00:00:00,000 → 00:00:03,770', 'ক্লড দিয়ে ভিডিও বানাচ্ছেন,'), ('00:00:03,990 → 00:00:08,830', 'সেই একই স্লাইড, একই সাউন্ড।'))):
        at = T(6, 16) + k * .45
        text(im, 140, y + 190 + k * 120, stamp, 30, 500, SOFT, alpha=clamp((t - at) / .2))
        text(im, 140, y + 244 + k * 120, pb.typed(s, t, at, 40), 40, 600)


live(s6, srt_card)
cue(T(6, 15) - .15, 'pop-medium-bubble', -6)
typekeys('ক্লড দিয়ে ভিডিও', T(6, 16), 40)
typekeys('সেই একই স্লাইড', T(6, 16) + .45, 40)
live(s6, lambda im, d, t: mac_click(im, t, T(6, 5) - .25, T(6, 6) - .1, (500, 1500), (840, 1000)) if t < T(6, 9) + .4 else None)
live(s6, lambda im, d, t: mac_click(im, t, T(6, 10), T(6, 11) - .05, (850, 1550), (330, 1270)) if t < T(6, 11) + .08 else None)

# ---------- 7 two files -> new scenes, captions, quiz
s7a = scene(27.95, 31.45)
for i, (n, k, x) in enumerate((('voice.wav', 'wave', 100), ('voice.srt', 'cc', 570))):
    def f(im, d, n=n, k=k, x=x):
        card(im, (x, 620, x + 410, 790), 40)
        glyph(ImageDraw.Draw(im), k, x + 80, 705, 74)
        text(im, x + 150, 722, n, 44, 700)
    add(s7a, T(7, 0) + i * .2, 'down', f, 'bookPlace%d' % (i + 2), -5)
card_add(s7a, T(7, 2), 'rise', (50, 880, 1030, 1600), 'whoosh-medium-soft', -9, fl=False)
TRACKS = (('সিন', INK, ((0, .24), (.25, .22), (.48, .3), (.79, .21))), ('ক্যাপশন', BLUE, ((.02, .12), (.16, .18), (.36, .1), (.5, .2), (.74, .16))),
          ('ভয়েস', GREEN, ((0, 1),)), ('ইফেক্টস', CLAY, ((.0, .05), (.25, .06), (.41, .04), (.48, .07), (.66, .04), (.79, .08))))
for i, (name, col, clips) in enumerate(TRACKS):
    y = 960 + i * 150
    add(s7a, T(7, 2) + .05 + i * .06, 'rise', lambda im, d, y=y, name=name: text(im, 90, y + 66, name, 36, 700), None, 0, False)
    for j, (a, w) in enumerate(clips):
        def clip(im, d, a=a, w=w, y=y, col=col, name=name):
            x0 = 260 + a * 720
            d.rounded_rectangle((x0, y, x0 + w * 720 - 8, y + 108), 18, fill=col)
            if name == 'ভয়েস':
                for k in range(70):
                    h = 6 + 36 * abs(math.sin(k * 1.3) * math.sin(k * .23 + 1))
                    d.line((x0 + 14 + k * 9.8, y + 54 - h, x0 + 14 + k * 9.8, y + 54 + h), fill=WHITE, width=4)
        add(s7a, T(7, 2) + .2 + j * .28 + i * .07, 'wipe', clip, ('click-clip-soft' if i == 0 else 'click-tap-soft' if i == 1 else None), -10, False)


def head(im, d, t):
    if t > T(7, 2) + .2:
        x = 260 + 720 * clamp((t - T(7, 2) - .2) / (31.3 - T(7, 2) - .2))
        d.line((x, 920, x, 1570), fill=RED, width=6)
        d.polygon([(x - 20, 905), (x + 20, 905), (x, 942)], fill=RED)


live(s7a, head)
cue(T(7, 2) + .2, 'data-progress-long', -15)

s7b = scene(31.45, 34.35)
card_add(s7b, 31.47, 'pop', (90, 640, 990, 1120), 'whoosh-fast-soft', -9, fl=False)
CAP = [('ওয়ার্ড', T(7, 9)), ('বাই', T(7, 10)), ('ওয়ার্ড', T(7, 11)), ('ক্যাপশন', T(7, 12))]


def cap(im, d, t):
    if t < 31.6 or t > T(7, 13) - .05:
        return
    total = sum(width(w, 70, 700) for w, _ in CAP[:3]) + 60
    x = 540 - total / 2
    for i, (w, at) in enumerate(CAP):
        ww = width(w, 70, 700)
        if i < 3:
            xx, y = x, 830
            x += ww + 30
        else:
            xx, y = 540 - ww / 2, 990
        cur = at <= t < (CAP[i + 1][1] if i < 3 else 99)
        if cur:
            d.rounded_rectangle((xx - 14, y - 72, xx + ww + 14, y + 26), 20, fill=AMBER)
        text(im, xx, y, w, 70, 700, INK if t >= at else FAINT)


live(s7b, cap)
for _, at in CAP:
    cue(at, 'pop-small-in', -5)


def quiz(im, d, t):
    at = T(7, 13)
    if t < at - .05:
        return
    d.rounded_rectangle((100, 650, 980, 1110), 36, fill=WHITE)
    text(im, 540, 760, 'কুইজ!', 90, 700, INK, 'm')
    for i, s in enumerate(('A  সমুদ্রের রং', 'B  আলো ছড়িয়ে যায়')):
        p = back((t - at - i * .1) / .3)
        x = 160 + (1 - p) * (-500 if i == 0 else 500)
        d.rounded_rectangle((x, 830 + i * 135, x + 760, 940 + i * 135), 34, fill=(240, 240, 243))
        text(im, x + 40, 905 + i * 135, s, 52, 700)


live(s7b, quiz)
cue(T(7, 13) - .05, 'sting-playful-short', -12)


def ring(im, d, t):
    at = T(7, 13)
    if t >= at:
        u = clamp((t - at) / .55)
        d.arc((440, 1230, 640, 1430), -90, -90 + 360 * u, fill=AMBER, width=22)
        text(im, 540, 1365, '৩২১'[min(2, int(u * 3))], 96, 700, INK, 'm')


live(s7b, ring)
for k in range(3):
    cue(T(7, 13) + k * .18, 'data-tick', -5)

# ---------- 8 sound
s8 = scene(34.35, 39.8)


def beeps(im, d, t):
    if t < 34.6 or t > T(8, 5) - .02:
        return
    out = clamp((t - (T(8, 5) - .18)) / .16) ** 2
    dx = -1100 * out
    card(im, (90 + dx, 700, 990 + dx, 1140), 44)
    d = ImageDraw.Draw(im)
    for i in range(6):
        if t > 34.55 + i * .12:
            x = 160 + i * 132 + dx
            d.rounded_rectangle((x, 820, x + 100, 990), 24, fill=(214, 214, 218))
            text(im, x + 50, 1060, ('বিপ', 'বুপ')[i % 2], 40, 600, SOFT, 'm')
    if t > T(8, 4):
        p = back((t - T(8, 4)) / .3)
        glyph(d, 'cross', 540 + dx, 905, max(10, 260 * p), RED)


live(s8, beeps)
for i in range(6):
    cue(34.55 + i * .12, 'tone-step-3', -13)
cue(T(8, 4), 'notification-error-soft', -7)
cue(T(8, 5) - .33, 'whoosh-fast-medium', -8)
ROWS = (('সিন চেঞ্জ', 'whoosh-medium-medium', 'whoosh', .03, .22), ('কার্ড আসা', 'pop-large-in', 'pop', .2, .14), ('কাচ ভাঙা', 'impactGlass_medium_000', 'glass', .4, .22),
        ('টাইপ করা', 'keyboard-typing-quick-short', 'keyboard', .55, .28), ('ক্লিক', 'click-mouse-firm', 'click', .82, .14))
P0, P1 = T(8, 6) - .05, 39.65
card_add(s8, T(8, 5), 'rise', (50, 640, 1030, 1420), 'whoosh-medium-soft', -10, fl=False)


def lanes(im, d, t):
    if t < T(8, 5) + .15:
        return
    u = clamp((t - P0) / (P1 - P0))
    for i, (label, _, tag, a, w) in enumerate(ROWS):
        y = 730 + i * 135
        text(im, 95, y + 40, label, 38, 700, alpha=clamp((t - T(8, 5) - .15 - i * .08) / .2))
        d.rounded_rectangle((350, y + 20, 970, y + 30), 5, fill=LINE)
        x, ww = 350 + a * 620, max(w * 620, 130)
        hit = u > a
        lift = 10 * max(0, 1 - abs(u - a - .05) / .06)
        d.rounded_rectangle((x, y - 18 - lift, x + ww, y + 68 + lift), 24, fill=(GREEN if tag == 'glass' else INK) if hit else (206, 206, 212))
        text(im, x + ww / 2, y + 38, tag, 32, 700, WHITE, 'm')
    if t >= P0:
        x = 350 + 620 * u
        d.line((x, 670, x, 1390), fill=CLAY, width=7)
        d.ellipse((x - 17, 653, x + 17, 687), fill=CLAY)


live(s8, lanes)
for label, snd, tag, a, w in ROWS:
    cue(P0 + a * (P1 - P0), snd, -4)

# ---------- 9 showcase
CW, CH = 560, 996
CLIPS = H_ + '/clips'
_F = {}


def clip_frame(name, k):
    path = f'{CLIPS}/{name}/{k:03d}.jpg'
    if path not in _F:
        if len(_F) > 80:
            _F.clear()
        _F[path] = Image.open(path).convert('RGBA')
    return _F[path]


def mini(name, t, w=CW, h=CH):
    """One reference card: a moving excerpt of an earlier video with rounded corners."""
    n = len(os.listdir(f'{CLIPS}/{name}'))
    img = clip_frame(name, 1 + int(max(0, t) * 30) % n).resize((w, h), Image.BILINEAR)
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 46, fill=255)
    img.putalpha(mask)
    return img


def framed(im, sprite, cx, cy):
    x, y = int(cx - sprite.width / 2), int(cy - sprite.height / 2)
    if x >= im.width or x + sprite.width <= 0:
        return
    shadow(im, (x, y, x + sprite.width, y + sprite.height), 46, alpha=75, dx=20, dy=30, blur=30)
    if x < im.width and x + sprite.width > 0:
        im.alpha_composite(sprite, (max(0, x), y), (max(0, -x), 0))


# never two from the same video side by side
ORDER = ['mosha1', 'chorabali1', 'pump1', 'jhakuni1', 'promo3', 'pathor1', 'tesla1', 'window2']
WALL_ORDER = ['window1', 'mosha1', 'chorabali1', 'pathor1', 'promo3', 'jhakuni1', 'pump1', 'window2',
              'tesla1', 'mosha2', 'promo1', 'chorabali2', 'pathor2', 'window3', 'promo2', 'pump2']


def carousel(t):
    img = canvas()
    grid(img, 540, 1100, 560)
    start = 39.8
    pos = (t - start) / .46
    k = int(pos)
    f = ease(clamp((pos - k) / .5))
    centre = k - 1 + f if k else 0
    items = []
    for i in range(len(ORDER)):
        off = i - centre - 1
        if -1.8 < off < 1.8:
            items.append((abs(off), off, i))
    for dist, off, i in sorted(items, reverse=True):
        s = 1 - .2 * min(1, dist)
        w, h = int(CW * s), int(CH * s)
        framed(img, mini(ORDER[i], t - start, w, h), 540 + off * 490, 1150)
    return img


def big(t, name, at):
    img = canvas()
    grid(img, 540, 1100, 560)
    s = .9 + .1 * back((t - at) / .35)
    framed(img, mini(name, t - at, int(640 * s), int(1138 * s)), 540, 1170)
    return img


def wall(t, at):
    img = canvas()
    grid(img, 540, 1100, 620)
    for i, name in enumerate(WALL_ORDER):
        a = at + i * .045
        if t >= a:
            k = max(.1, .5 + .5 * back((t - a) / .3))
            cx = 156 + (i % 4) * 256
            cy = 700 + (i // 4) * 310 - (t - at) * 22
            framed(img, small(name, t - at, k), cx, cy)
    return img


def small(name, t, k):
    w, h = int(232 * k), int(294 * k)
    n = len(os.listdir(f'{CLIPS}/{name}'))
    img = clip_frame(name, 1 + int(max(0, t) * 30) % n)
    top = 260 if name.startswith('promo') else 100
    img = img.crop((0, top, 720, top + 912)).resize((w, h), Image.BILINEAR)
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    img.putalpha(mask)
    return img


B1, B2, WALL = T(9, 6) - .08, T(9, 7) - .08, T(9, 8) - .08


def showcase(t):
    if t < B1:
        return carousel(t)
    if t < B2:
        return big(t, 'window3', B1)
    if t < WALL:
        return big(t, 'pathor2', B2)
    return wall(t, WALL)


for k in range(5):
    cue(39.8 + k * .46, ('swipe-fast-soft', 'swipe-medium-soft', 'swipe-fast-firm', 'swipe-medium-firm', 'swipe-fast-soft')[k], -9)
cue(B1, 'impactGlass_light_000', -12)
cue(B1, 'move-zoom-in', -8)
cue(B2, 'impactWood_heavy_000', -6)
cue(B2, 'move-zoom-out', -9)
for i in range(16):
    cue(WALL + i * .045, ('pop-small-in', 'pop-small-bubble', 'click-tap-firm')[i % 3], -11)

# ---------- 10 call to action
SHOT = H_ + '/github.png'  # your own screenshot of the product page; a blank page stands in without one
GH = (Image.open(SHOT).convert('RGBA') if os.path.exists(SHOT) else Image.new('RGBA', (765, 900), (248, 248, 250, 255))).crop((0, 0, 765, 900))
GH = GH.resize((820, int(900 * 820 / 765)), Image.LANCZOS)
C0_ = 45.15 - CUT
C1_ = 47.4 - CUT


def browser(im, d):
    x0, y0 = 110, 690 if os.environ.get('PROMO_URL') else 600
    card(im, (x0, y0, x0 + 860, y0 + 100 + GH.height + 20), 40)
    d = ImageDraw.Draw(im)
    for k, c in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
        d.ellipse((x0 + 34 + k * 40, y0 + 36, x0 + 58 + k * 40, y0 + 60), fill=c)
    d.rounded_rectangle((x0 + 180, y0 + 22, x0 + 826, y0 + 76), 27, fill=(240, 240, 243))
    text(im, x0 + 503, y0 + 60, os.environ.get('PROMO_HOST', 'github.com/you'), 30, 500, SOFT, 'm')
    im.alpha_composite(GH, (x0 + 20, y0 + 100))


def url_pill(im, d):
    host, _, repo = os.environ.get('PROMO_URL', '').rpartition('/')
    card(im, (60, 515, 1020, 660), 44, fill=INK)
    text(im, 540, 575, host + '/', 40, 500, (200, 200, 206), 'm')
    text(im, 540, 632, repo, 46, 800, WHITE, 'm')


s10a = scene(C0_, C1_)
add(s10a, C0_ + .05, 'rise', browser, 'whoosh-medium-medium', -8, False)
add(s10a, T(10, 1) - .1, 'pop', lambda im, d: pill(im, 830, 1620, 'ফ্রি', 90, GREEN, padx=60), 'cinematic-drum-big', -12)
if os.environ.get('PROMO_URL'):
    add(s10a, C0_ + .25, 'rise', url_pill, 'pop-medium-in', -10, False)
live(s10a, lambda im, d, t: mac_click(im, t, T(10, 2) - .1, T(10, 3), (920, 1700), (868, 930)))
cue(T(10, 3), 'click-mouse-firm', -3)

s10 = scene(C1_, DUR)
TYPE_AT = T(10, 8) - .1
CLICK = T(10, 8) + .55
card_add(s10, T(10, 4) - .15, 'rise', (70, 620, 1010, 1560), 'whoosh-fast-soft', -9, fl=False)


IG_BLUE, IG_GREY = (0, 149, 246), (115, 115, 120)
CREATOR = os.environ.get('PROMO_CREATOR', 'Creator')
FACE = H_ + '/avatar.png'
FACE = Image.open(FACE).convert('RGBA') if os.path.exists(FACE) else None
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'


def emojis():
    """The quick reaction row; skipped where the emoji font is missing."""
    if not os.path.exists(EMOJI):
        return []
    from PIL import ImageFont
    f, out = ImageFont.truetype(EMOJI, 109), []
    for c in ('\u2764\ufe0f', '\U0001F64C', '\U0001F525', '\U0001F44F', '\U0001F622', '\U0001F60D', '\U0001F62E', '\U0001F602'):
        g = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((2, 6), c, font=f, embedded_color=True)
        out.append(g.crop(g.getbbox()).resize((60, 56), Image.LANCZOS))
    return out


ROW = emojis()


def avatar(im, cx, cy, r, bg=(206, 208, 214), face=None):
    """A profile picture, or a plain person icon inside a disc."""
    size = r * 2 * 4
    a = Image.new('RGBA', (size, size), bg + (255,))
    if face is not None:
        a = face.resize((size, size), Image.LANCZOS)
    else:
        d = ImageDraw.Draw(a)
        d.ellipse((size * .33, size * .2, size * .67, size * .54), fill=WHITE)
        d.ellipse((size * .17, size * .6, size * .83, size * 1.2), fill=WHITE)
    m = Image.new('L', (size, size), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    a.putalpha(m)
    im.alpha_composite(a.resize((r * 2, r * 2), Image.LANCZOS), (int(cx - r), int(cy - r)))


def heart_icon(d, x, y, k=1.0, col=IG_GREY):
    pts = []
    for i in range(61):
        t = i / 60 * 2 * math.pi
        pts.append((x + 16 * math.sin(t) ** 3 * k, y - (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * k))
    d.line(pts, fill=col, width=4, joint='curve')


def row(im, x, y, r, name, tag, body, size, face=None, bg=(150, 156, 170)):
    avatar(im, x + r, y + r, r, bg, face)
    d = ImageDraw.Draw(im)
    tx = x + r * 2 + 26
    text(im, tx, y + 28, name, 32, 700)
    text(im, tx + width(name, 32, 700) + 16, y + 28, tag, 28, 500, IG_GREY)
    text(im, tx, y + 92, body, size, 500)
    text(im, tx, y + 146, 'Reply', 27, 700, IG_GREY)
    heart_icon(d, 935, y + 70, 1.25)


def comment(im, d, t):
    if t < T(10, 4):
        return
    d.rounded_rectangle((500, 648, 580, 658), 5, fill=(200, 200, 206))
    text(im, 540, 722, 'Comments', 40, 700, INK, 'm')
    d.line([(956, 690), (905, 709), (927, 716), (936, 738), (956, 690), (927, 716)], fill=INK, width=4, joint='curve')
    d.line((70, 756, 1010, 756), fill=LINE, width=3)
    word = 'repo'
    n = int(clamp((t - TYPE_AT) * 9, 0, 4))
    sent = t >= CLICK + .08
    if not sent:
        text(im, 540, 1010, 'No comments yet', 44, 700, INK, 'm', alpha=1 - clamp((t - CLICK) / .08))
        text(im, 540, 1066, 'Start the conversation.', 32, 500, IG_GREY, 'm', alpha=1 - clamp((t - CLICK) / .08))
    else:
        p = back((t - CLICK - .08) / .35)
        row(im, 108, int(796 + (1 - p) * 60), 44, 'আপনি', 'now', 'repo', 54)
    if t > T(10, 10) - .05:
        p = back((t - T(10, 10) + .05) / .35)
        row(im, 202, int(1006 + (1 - p) * 60), 36, CREATOR, '· Author', 'লিঙ্ক পাঠিয়ে দিলাম', 42, FACE, (13, 133, 120))
    d = ImageDraw.Draw(im)
    d.line((70, 1290, 1010, 1290), fill=LINE, width=3)
    for k, g in enumerate(ROW):
        im.alpha_composite(g, (118 + k * 112, 1322))
    avatar(im, 160, 1470, 46, (150, 156, 170))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((230, 1420, 968, 1520), 50, outline=(214, 214, 220), width=3)
    shown = '' if sent else word[:n]
    text(im, 270, 1490, shown or 'Add a comment…', 52 if shown else 36, 600 if shown else 400, INK if shown else IG_GREY)
    if t < CLICK and int(t * 2.6) % 2 == 0:
        cx = 273 + (width(shown, 52, 600) if shown else 0)
        d.line((cx, 1443, cx, 1497), fill=IG_BLUE, width=4)
    if n and not sent:
        k = 1 - .16 * max(0, 1 - abs(t - CLICK) / .14)
        d.rounded_rectangle((916 - 42 * k, 1470 - 34 * k, 916 + 42 * k, 1470 + 34 * k), 34 * k, fill=IG_BLUE)
        d.line((916, 1490, 916, 1451), fill=WHITE, width=8)
        d.line([(898, 1468), (916, 1450), (934, 1468)], fill=WHITE, width=8, joint='curve')


live(s10, comment)
for i, k in enumerate(('keyboard-letter-firm', 'keyboard-letter-medium', 'keyboard-letter-soft', 'keyboard-letter-medium')):
    cue(TYPE_AT + (i + 1) / 9, k, -4)
cue(CLICK, 'click-mouse-firm', -2)
cue(CLICK + .1, 'pop-large-in', -7)
cue(T(10, 10) - .05, 'notification-success-chime', -9)
live(s10, lambda im, d, t: mac_click(im, t, TYPE_AT + .15, CLICK, (640, 1720), (920, 1476)) if t < CLICK + .7 else None)

# ---------- kinetic text
def ph(line, rows, bold=(), upto=None):
    return (T(line, rows[0][0]) - .08, line, rows, set(bold))


PHASES = [
    ph(1, [[0, 1, 2], [3], [4, 5, 6], [7, 8]], (2, 8)),
    ph(2, [[0, 1, 2], [3, 4, 5, 6]], (1, 2, 5)), ph(2, [[7, 8, 9], [10, 11]], (10,)),
    ph(3, [[0, 1, 2], [3, 4]], (4,)),
    ph(4, [[0, 1, 2, 3], [4, 5, 6]], (2, 5)), ph(4, [[7, 8], [9, 10, 11]], (9,)),
    ph(5, [[0, 1, 2], [3, 4], [5, 6]], (1, 4)),
    ph(6, [[0, 1, 2], [3, 4], [5, 6]], (3, 4)), ph(6, [[7, 8, 9]], (7, 8)),
    ph(6, [[10, 11, 12], [13, 14]], (13,)), ph(6, [[15, 16], [17, 18]], (15, 16)),
    ph(7, [[0, 1, 2], [3, 4, 5], [6, 7, 8]], (5, 6)), ph(7, [[9, 10, 11, 12]], (12,)), ph(7, [[13, 14]], (14,)),
    ph(8, [[0, 1], [2, 3, 4]], (1,)), ph(8, [[5, 6, 7], [8, 9], [10, 11]], (10, 11)),
    ph(9, [[0, 1], [2, 3, 4, 5]], (5,)), ph(9, [[6, 7]], (6, 7)), ph(9, [[8, 9], [10, 11]], (10, 11)),
    ph(10, [[0, 1], [2, 3]], (1, 2)), ph(10, [[4, 5], [6, 7, 8]], (8,)), ph(10, [[9, 10, 11]], (9, 10, 11)),
]


def kinetic(img, t):
    cur = None
    for p in PHASES:
        if t >= p[0]:
            cur = p
    if not cur:
        return
    at0, line, rows, bold = cur
    y = 250
    for row in rows:
        items = []
        for k in row:
            w = L[line][k]['w'].rstrip(',।')
            size, wt = (86, 700) if k in bold else (64, 500)
            items.append((w, size, wt, L[line][k]['t0']))
        big = max(s for _, s, _, _ in items)
        y += int(big * 1.22)
        total = sum(width(w, s, wt) for w, s, wt, _ in items) + 18 * (len(items) - 1)
        x = 540 - total / 2
        for w, s, wt, at in items:
            p = ease((t - at + .1) / .24) if not (line == 1 and row is rows[0]) else max(.55, ease((t - at + .1) / .24))
            fill = tuple(int(a + (b - a) * p) for a, b in zip(FAINT, INK))
            text(img, x, y + (1 - p) * s * .45, w, s, wt, fill, alpha=p)
            x += width(w, s, wt) + 18


SECTIONS = [(0, s1), (3.85, s2), (8.9, s3), (12.95, 'pb'), (17.4, s5), (20.6, s6), (27.95, s7a), (31.45, s7b), (34.35, s8), (39.8, 'show'), (C0_, s10a), (C1_, s10)]
TRANS = ['flash', 'push', 'flash', 'push', 'flash', 'push', 'flash', 'push', 'flash', 'flash', 'push']
for i, ((st, _), kind) in enumerate(zip(SECTIONS[1:], TRANS)):
    cue(st - .16, ('whoosh-fast-soft', 'swipe-medium-soft', 'reverse-whoosh-short-soft', 'whoosh-medium-soft', 'swish-medium')[i % 5] if kind == 'push' else ('reverse-whoosh-short-soft', 'shimmer-short-soft', 'whoosh-fast-medium')[i % 3], -10)


DY = {3: 160, 5: 80, 7: 150, 8: 120}


def visual(i, t):
    base = raw(i, t)
    if i not in DY:
        return base
    out = canvas()
    out.paste(base, (0, DY[i]))
    return out


def raw(i, t):
    st, s = SECTIONS[i]
    if s == 'pb':
        return pb.frame(t - st)
    if s == 'show':
        return showcase(t)
    return s.frame(max(0, t - st))


def frame(t):
    i = max(k for k, (st, _) in enumerate(SECTIONS) if st <= t)
    half = .17
    img = None
    if i + 1 < len(SECTIONS) and SECTIONS[i + 1][0] - t < half:
        p = (t - SECTIONS[i + 1][0] + half) / (2 * half)
        j = i + 1
    elif i and t - SECTIONS[i][0] < half:
        p = .5 + (t - SECTIONS[i][0]) / (2 * half)
        j, i = i, i - 1
    else:
        p = None
    if p is None:
        img = visual(i, t)
        kinetic(img, t)
    else:
        a, b = visual(i, min(t, SECTIONS[j][0] - .001)), visual(j, max(t, SECTIONS[j][0]))
        kinetic(a, SECTIONS[j][0] - .1)
        kinetic(b, max(t, SECTIONS[j][0]))
        if TRANS[j - 1] == 'push':
            img = push(a, b, p)
        else:
            img = blur_flash(a if p < .5 else b, p)
    if not (8.9 <= t < 13 or 39.8 <= t):
        text(img, 540, 1830, 'Bangla Explainer Shorts', 40, 700, (170, 170, 176), 'm')
    return img


# ---------- clicks, pops and alerts come from the Kenney Interface Sounds and UI Audio packs
SWAP = {
    'click-mouse-firm': ('mouseclick1',), 'click-mouse-medium': ('mouserelease1',), 'metalClick': ('switch_004', 'metalClick'),
    'click-clip-soft': ('switch1', 'switch2', 'switch3'), 'click-tap-soft': ('click_002', 'click_003', 'click_004'), 'click-tap-firm': ('select_002', 'select_003'),
    'click-snap-firm': ('switch4',), 'click-button-medium': ('click1', 'click2'),
    'pop-large-in': ('maximize_003', 'maximize_006'), 'pop-medium-in': ('drop_001', 'drop_002', 'drop_003'), 'pop-small-in': ('pluck_001', 'drop_004'),
    'pop-small-bubble': ('pluck_002', 'select_005'), 'pop-medium-bubble': ('maximize_008',), 'pop-large-bubble': ('confirmation_003',),
    'notification-success-clear': ('confirmation_001',), 'notification-success-chime': ('confirmation_002',), 'notification-error-soft': ('error_004',),
    'data-tick': ('tick_001', 'tick_002'), 'foley-glass-touch': ('glass_002',), 'data-progress-long': ('scroll_003',), 'data-progress-short': ('scroll_001',),
    'bookFlip1': ('open_001', 'bookFlip1'), 'bookFlip2': ('rollover2', 'bookFlip2'), 'bookFlip3': ('rollover4', 'bookFlip3'),
}


def remap(cues):
    used, out = {}, []
    for at, name, gain in cues:
        if name in SWAP:
            k = used.get(name, 0)
            used[name] = k + 1
            name = SWAP[name][k % len(SWAP[name])]
        out.append((at, name, gain))
    return out


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        for a in sys.argv[2:]:
            frame(float(a)).convert('RGB').resize((540, 960), Image.LANCZOS).save(f'{H_}/still_{a}.jpg', quality=88)
    elif mode == 'part':
        k, n = int(sys.argv[2]), int(sys.argv[3])
        total = int(DUR * FPS)
        a, b = total * k // n, total * (k + 1) // n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', '30', '-i', '-',
                              '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', f'{H_}/out/part_{k:02d}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b):
            p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close()
        if p.wait():
            raise SystemExit('ffmpeg failed')
    elif mode == 'sfx':
        CUES[:] = remap(CUES)
        sound.mix(CUES, DUR, H_ + '/sfxwav', H_ + '/sfx/sfx.wav')
        print(len(CUES), 'cues', len({c[1] for c in CUES}), 'sounds')
