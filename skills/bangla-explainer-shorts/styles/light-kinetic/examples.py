"""Animated example scenes (no subtitle bar). usage: python3 examples.py <stills_dir> [reel.mp4 <sfx_dir>]"""
import math, os, random, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw
from kit import *
from motion import Scene, push
import prompt_box as pb

RED, GREEN, SAND, BLUE, AMBER = (222, 72, 62), (13, 133, 120), (224, 180, 118), (46, 110, 214), (240, 164, 40)
WHITE, LINE = (255, 255, 255), (228, 228, 232)


def title(sc, a, b, y=330):
    sc.add(0.05, 'rise', lambda im, d: text(im, W / 2, y, a, 58, 500, SOFT, 'm'), float_=False)
    sc.add(0.16, 'rise', lambda im, d: text(im, W / 2, y + 112, b, 100, 700, INK, 'm'), float_=False)


def chip(sc, at, cx, cy, s, fill=INK, mode='pop', sound='pop-medium-in', size=46):
    sc.add(at, mode, lambda im, d: pill(im, cx, cy, s, size, fill, weight=700), sound, -9)


def box(sc, at, xy, mode='rise', sound='whoosh-fast-soft', fill=CARD, r=40):
    sc.add(at, mode, lambda im, d: card(im, xy, r, fill), sound, -12, float_=False)


def window():
    sc = Scene(2.6)
    title(sc, 'জানালা কেন', 'গোল?')
    for i, (x, rad, col) in enumerate(((110, 20, RED), (590, 150, GREEN))):
        def draw(im, d, x=x, rad=rad):
            card(im, (x, 640, x + 380, 1180), 60)
            ImageDraw.Draw(im).rounded_rectangle((x + 50, 700, x + 330, 1120), rad, fill=(186, 222, 244), outline=(150, 150, 156), width=14)
        sc.add(0.35 + i * 0.25, 'left' if i == 0 else 'right', draw, 'swipe-medium-soft', -10, float_=False)
    def crack(im, d, t):
        p = ease((t - 1.15) / 0.3)
        if p > 0:
            pts = [(160, 720), (210, 790), (188, 850), (268, 915), (240, 990), (310, 1050)]
            d.line(pts[:max(2, int(len(pts) * p))], fill=RED, width=10, joint='curve')
    sc.live(crack)
    sc.cue(1.15, 'impactGlass_medium_001', -6)
    chip(sc, 1.35, 300, 1290, 'ফাটল', RED)
    chip(sc, 1.65, 780, 1290, 'নিরাপদ', GREEN)
    return sc


def mosquito():
    sc = Scene(2.6)
    title(sc, 'মশা খোঁজে', 'আপনার শ্বাস')
    sc.add(0.3, 'pop', lambda im, d: disc(im, 540, 1010, 190), 'pop-large-in')
    def person(im, d):
        d.ellipse((492, 896, 588, 992), fill=INK)
        d.rounded_rectangle((452, 1010, 628, 1140), 80, fill=INK)
    sc.add(0.45, 'pop', person)
    def bubbles(im, d, t):
        for i in range(9):
            u = ((t - 0.7) * 0.75 + i / 9) % 1
            if t > 0.7 + i * 0.05:
                x, y, r = 640 + 260 * u + 30 * math.sin(u * 9 + i), 940 - 300 * u, 16 + 34 * u
                d.ellipse((x - r, y - r, x + r, y + r), outline=GREEN + (int(255 * (1 - u)),), width=6)
        if t > 1.0:
            a = t * 3.4
            x, y = 540 + 330 * math.cos(a), 1040 + 250 * math.sin(a)
            flap = 10 * math.sin(t * 60)
            for dx in (-1, 1):
                d.ellipse((x + dx * 34 - 40, y - 74 - flap, x + dx * 34 + 40, y - 14), fill=(140, 140, 152, 150))
            d.ellipse((x - 28, y - 28, x + 28, y + 28), fill=INK)
            d.ellipse((x - 58, y - 4, x - 14, y + 26), fill=INK)
            d.line((x + 20, y + 8, x + 66, y + 44), fill=INK, width=8)
            for k in (-30, 0, 30):
                d.line((x + k * .4, y + 20, x + k, y + 66), fill=INK, width=5)
    sc.live(bubbles)
    for i in range(3):
        sc.cue(0.75 + i * 0.3, 'pop-small-bubble', -12)
    chip(sc, 1.5, 540, 1400, 'CO2 আর ঘাম', INK)
    return sc


def heartbeat():
    sc = Scene(2.4)
    title(sc, 'ঘুমের মধ্যে', 'হঠাৎ ঝাঁকুনি')
    box(sc, 0.3, (80, 660, 1000, 1260))
    pts = []
    for x in range(130, 955, 6):
        u = (x - 130) / 825
        y = 960 + 18 * math.sin(u * 40)
        if 0.56 < u < 0.72:
            y += -230 * math.sin((u - .56) / .16 * 2 * math.pi) * 1.0
        pts.append((x, y))
    def ecg(im, d, t):
        n = int(len(pts) * ease((t - 0.6) / 1.3))
        if n > 1:
            col = RED if n > len(pts) * .56 else GREEN
            d.line(pts[:n], fill=col, width=10, joint='curve')
            x, y = pts[n - 1]
            d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=col)
    sc.live(ecg)
    sc.cue(0.65, 'data-progress-short', -12)
    sc.cue(1.35, 'impact-medium-soft', -8)
    chip(sc, 1.5, 540, 1400, 'হিপনিক জার্ক', INK)
    return sc


def quicksand():
    sc = Scene(2.6)
    title(sc, 'চোরাবালিতে', 'পুরো ডুববেন?')
    box(sc, 0.3, (90, 640, 990, 1400))
    def scene(im, d, t):
        y = 680 + 200 * ease((t - 0.55) / 0.9) + 8 * math.sin(t * 6)
        d.ellipse((490, y, 590, y + 100), fill=INK)
        d.rounded_rectangle((466, y + 112, 614, y + 330), 60, fill=INK)
        d.rounded_rectangle((100, 1120, 980, 1390), 34, fill=SAND + (236,))
        for i in range(60):
            r = random.Random(i)
            x, yy = r.uniform(130, 950), r.uniform(1140, 1370)
            d.ellipse((x, yy, x + 9, yy + 9), fill=(196, 148, 90))
        p = ease((t - 1.5) / 0.4)
        if p > 0:
            d.line((760, 1300, 760, 1300 - 250 * p), fill=GREEN, width=22)
            d.polygon([(720, 1300 - 250 * p), (800, 1300 - 250 * p), (760, 1240 - 250 * p)], fill=GREEN)
    sc.live(scene)
    sc.cue(0.6, 'faller-1s-soft', -12)
    sc.cue(1.5, 'zip-in-medium', -8)
    chip(sc, 1.8, 540, 1520, 'না, বালি ভারী', GREEN)
    return sc


def rails():
    sc = Scene(2.6)
    title(sc, 'লাইনে এত', 'পাথর কেন?')
    box(sc, 0.25, (70, 620, 1010, 1400))
    r = random.Random(3)
    def stones(im, d):
        for _ in range(520):
            y = r.uniform(1090, 1330)
            half = 190 + (y - 1090) * 0.9
            x, s = r.uniform(540 - half, 540 + half), r.uniform(16, 32)
            g = r.randint(128, 190)
            d.polygon([(x - s, y), (x - s * .3, y - s * .8), (x + s, y - s * .2), (x + s * .5, y + s * .7)], fill=(g, g - 8, g - 18), outline=(g - 34, g - 40, g - 46))
    sc.add(0.45, 'rise', stones, 'impactGeneric_light_002', -8, float_=False)
    sc.add(0.7, 'down', lambda im, d: d.rounded_rectangle((280, 1020, 800, 1086), 16, fill=(122, 84, 52)), 'impactWood_light_001', -8, float_=False)
    sc.add(0.9, 'down', lambda im, d: (d.rectangle((486, 966, 594, 1020), fill=(70, 74, 82)), d.rounded_rectangle((440, 940, 640, 972), 12, fill=(96, 100, 110))), 'impactMetal_light_000', -8, float_=False)
    def wheel(im, d):
        d.ellipse((430, 720, 650, 940), fill=INK)
        d.ellipse((500, 790, 580, 870), fill=(150, 150, 158))
    sc.add(1.1, 'left', wheel, 'impactMetal_medium_001', -10, float_=False)
    def load(im, d, t):
        p = ease((t - 1.45) / 0.5)
        if p > 0:
            for x0, dx in ((350, -150), (440, -75), (540, 0), (640, 75), (730, 150)):
                ex, ey = x0 + dx * p, 1100 + 190 * p
                d.line((x0, 1100, ex, ey), fill=BLUE, width=16)
                d.polygon([(ex - 26, ey), (ex + 26, ey), (ex + dx * .12, ey + 40)], fill=BLUE)
    sc.live(load)
    sc.cue(1.45, 'swish-medium', -9)
    chip(sc, 1.8, 540, 1480, 'ওজন ছড়িয়ে দেয়', BLUE)
    return sc


def pump():
    sc = Scene(2.6)
    title(sc, 'পাম্পে আগুন', 'কে লাগায়?')
    for i, (name, lvl, col) in enumerate((('ফোন', .06, GREEN), ('স্ট্যাটিক স্পার্ক', .9, RED))):
        y = 700 + i * 320
        def draw(im, d, y=y, name=name):
            card(im, (100, y, 980, y + 250), 44)
            text(im, 160, y + 100, name, 56, 700)
            ImageDraw.Draw(im).rounded_rectangle((160, y + 150, 920, y + 196), 23, fill=(234, 234, 238))
        sc.add(0.35 + i * 0.25, 'left' if i == 0 else 'right', draw, 'swipe-fast-soft', -10, float_=False)
        def bar(im, d, t, y=y, lvl=lvl, col=col, at=1.0 + i * 0.35):
            w = 760 * lvl * ease((t - at) / 0.6)
            if w > 1:
                d.rounded_rectangle((160, y + 150, 160 + max(46, w), y + 196), 23, fill=col)
        sc.live(bar)
        sc.cue(1.0 + i * 0.35, 'data-bar-grow', -11)
    sc.cue(1.75, 'impactGlass_light_002', -8)
    chip(sc, 1.9, 540, 1460, 'আগে বডি ছুঁয়ে নিন', INK)
    return sc


def quiz():
    sc = Scene(2.8)
    title(sc, 'কুইজ টাইম', 'উত্তর কোনটা?')
    for i, s in enumerate(('যাত্রীর জানালা', 'ছাদের অ্যান্টেনা')):
        y = 660 + i * 220
        def draw(im, d, y=y, s=s, i=i):
            card(im, (120, y, 960, y + 170), 44)
            ImageDraw.Draw(im).ellipse((160, y + 40, 250, y + 130), fill=(238, 238, 241))
            text(im, 205, y + 106, 'AB'[i], 46, 700, INK, 'm')
            text(im, 290, y + 108, s, 54, 700)
        sc.add(0.35 + i * 0.18, 'flip', draw, 'click-button-medium', -9, float_=False)
    def ring(im, d, t):
        if t > 0.8:
            u = clamp((t - 0.8) / 1.35)
            d.arc((420, 1180, 660, 1420), -90, -90 + 360 * u, fill=AMBER, width=24)
            if u < 1:
                text(im, 540, 1340, '৩২১'[min(2, int(u * 3))], 110, 700, INK, 'm')
            else:
                d.rounded_rectangle((120, 880, 960, 1050), 44, outline=GREEN, width=12)
                glyph(d, 'check', 900, 965, 66, GREEN)
    sc.live(ring)
    for i in range(3):
        sc.cue(0.8 + i * 0.45, 'data-tick', -7)
    sc.cue(2.15, 'notification-success-chime', -9)
    return sc


def before_after():
    sc = Scene(2.6)
    title(sc, 'একই টপিক', 'দুই রকম')
    def after(im, d):
        card(im, (120, 620, 960, 1320), 44)
        d = ImageDraw.Draw(im)
        d.ellipse((370, 720, 710, 1060), fill=(186, 222, 244))
        d.rounded_rectangle((450, 790, 630, 1000), 80, fill=WHITE, outline=(120, 120, 130), width=12)
        text(im, 540, 1180, 'গোল জানালা', 68, 700, INK, 'm')
        pill(im, 540, 1250, 'অ্যানিমেটেড', 34, GREEN)
    sc.add(0.25, 'pop', after, 'pop-large-in', float_=False)
    def before(im, d, t):
        x = 960 - 620 * ease((t - 0.8) / 1.0)
        if x > 124:
            d.rounded_rectangle((120, 620, x, 1320), 44, fill=(214, 214, 218))
            for i in range(5):
                if 190 + 40 < x:
                    d.rounded_rectangle((190, 760 + i * 100, min(x - 30, 800 - i * 60), 796 + i * 100), 18, fill=(184, 184, 190))
        d.line((x, 590, x, 1350), fill=INK, width=8)
        d.ellipse((x - 46, 924, x + 46, 1016), fill=INK)
        text(im, x, 990, '‹›', 56, 700, WHITE, 'm')
    sc.live(before)
    sc.cue(0.8, 'swipe-slow-soft', -8)
    sc.cue(1.75, 'click-latch-medium', -8)
    return sc


def timeline():
    sc = Scene(3.0)
    title(sc, 'ভিডিওর', 'টাইমলাইন')
    box(sc, 0.3, (50, 620, 1030, 1300))
    tracks = (('সিন', INK, ((0, .24), (.25, .22), (.48, .3), (.79, .21))), ('ক্যাপশন', BLUE, ((.02, .12), (.16, .18), (.36, .1), (.5, .2), (.74, .16))),
              ('ভয়েস', GREEN, ((0, 1),)), ('ইফেক্টস', CLAY, ((.0, .05), (.25, .06), (.41, .04), (.48, .07), (.66, .04), (.79, .08))))
    for i, (name, col, clips) in enumerate(tracks):
        y = 700 + i * 145
        sc.add(0.45 + i * 0.1, 'rise', lambda im, d, y=y, name=name: text(im, 90, y + 62, name, 34, 700), float_=False)
        for j, (a, w) in enumerate(clips):
            def draw(im, d, a=a, w=w, y=y, col=col, name=name):
                x0 = 260 + a * 720
                d.rounded_rectangle((x0, y, x0 + w * 720 - 8, y + 100), 18, fill=col)
                if name == 'ভয়েস':
                    for k in range(70):
                        h = 6 + 34 * abs(math.sin(k * 1.3) * math.sin(k * .23 + 1))
                        d.line((x0 + 14 + k * 9.8, y + 50 - h, x0 + 14 + k * 9.8, y + 50 + h), fill=WHITE, width=4)
            sc.add(0.6 + i * 0.1 + j * 0.08, 'wipe', draw, 'click-clip-soft' if i != 2 else None, -14, float_=False)
    def head(im, d, t):
        x = 260 + 720 * clamp((t - 1.3) / 1.6)
        d.line((x, 660, x, 1280), fill=RED, width=6)
        d.polygon([(x - 20, 645), (x + 20, 645), (x, 682)], fill=RED)
    sc.live(head)
    sc.cue(1.3, 'data-progress-long', -15)
    return sc


def number():
    sc = Scene(2.4)
    title(sc, 'একটা শর্ট', 'কত বড়?')
    box(sc, 0.3, (140, 660, 940, 1260), 'pop', 'pop-large-in')
    def count(im, d, t):
        v = int(55 * ease((t - 0.5) / 1.1))
        text(im, 540, 1020, ''.join('০১২৩৪৫৬৭৮৯'[int(c)] for c in str(v)), 300, 700, INK, 'm')
        text(im, 540, 1150, 'সেকেন্ড', 62, 500, SOFT, 'm')
        d.arc((440, 1330, 640, 1530), -90, -90 + 330 * ease((t - 0.5) / 1.1), fill=GREEN, width=20)
    sc.live(count)
    sc.cue(0.5, 'data-countup-short', -9)
    sc.cue(1.55, 'data-number-land', -8)
    return sc


def files():
    sc = Scene(2.8)
    title(sc, 'দুটো ফাইল', 'একটা ভিডিও')
    for i, (name, k, x) in enumerate((('voice.wav', 'wave', 90), ('voice.srt', 'cc', 580))):
        def draw(im, d, name=name, k=k, x=x):
            card(im, (x, 640, x + 410, 900), 44)
            glyph(ImageDraw.Draw(im), k, x + 205, 740, 90)
            text(im, x + 205, 860, name, 46, 700, INK, 'm')
        sc.add(0.35 + i * 0.2, 'down', draw, 'bookPlace%d' % (i + 1), -7)
    def arrows(im, d, t):
        p = ease((t - 0.95) / 0.45)
        for x in (295, 785):
            if p > 0:
                ex, ey = x + (540 - x) * p, 930 + 160 * p
                d.line((x, 930, ex, ey), fill=(150, 150, 156), width=8)
                d.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=INK)
    sc.live(arrows)
    sc.cue(0.95, 'zip-in-soft', -9)
    def film(im, d):
        card(im, (250, 1120, 830, 1420), 44, INK)
        d = ImageDraw.Draw(im)
        d.polygon([(500, 1190), (500, 1290), (590, 1240)], fill=WHITE)
        text(im, 540, 1380, 'short.mp4', 46, 700, WHITE, 'm')
    sc.add(1.45, 'pop', film, 'transform-inflate', -12)
    return sc


def palette():
    sc = Scene(2.4)
    title(sc, 'প্রতি ভিডিওতে', 'নতুন রং')
    for i, col in enumerate(((47, 122, 102), (224, 57, 107), (255, 176, 31), (47, 180, 217), (201, 163, 107))):
        def draw(im, d, i=i, col=col):
            card(im, (150, 620 + i * 160, 930, 760 + i * 160), 36, col, alpha=55, dx=14, dy=22, blur=22)
            text(im, 200, 710 + i * 160, '#%02X%02X%02X' % col, 44, 700, WHITE)
        sc.add(0.35 + i * 0.14, 'left' if i % 2 == 0 else 'right', draw, 'bookFlip%d' % (i % 3 + 1), -9)
    return sc


def steps():
    sc = Scene(2.8)
    title(sc, 'কাজ হয়', 'তিন ধাপে')
    def rail(im, d, t):
        p = ease((t - 0.4) / 1.4)
        d.line((220, 700, 220, 700 + 640 * p), fill=INK, width=8)
    sc.back.append(rail)
    for i, (s, k) in enumerate((('টপিক দিন', 'pen'), ('ভয়েস দিন', 'mic'), ('ভিডিও নিন', 'check'))):
        y = 700 + i * 320
        sc.add(0.45 + i * 0.5, 'pop', lambda im, d, y=y, k=k: (disc(im, 220, y, 92), glyph(ImageDraw.Draw(im), k, 220, y, 76, GREEN if k == 'check' else INK)), 'pop-medium-bubble', -9)
        def draw(im, d, y=y, s=s):
            card(im, (370, y - 90, 960, y + 90), 40)
            text(im, 430, y + 22, s, 62, 700)
        sc.add(0.55 + i * 0.5, 'right', draw, 'swish-soft', -10)
    return sc


def chat():
    sc = Scene(2.8)
    def bubble(at, y, s, mine, mode, sound):
        def draw(im, d):
            w = width(s, 46, 500) + 90
            x = 980 - w if mine else 100
            card(im, (x, y, x + w, y + 140), 60, INK if mine else CARD)
            text(im, x + 45, y + 86, s, 46, 500, WHITE if mine else INK)
        sc.add(at, mode, draw, sound, -9)
    title(sc, 'শুধু বলুন', 'কী বানাবেন')
    bubble(0.35, 640, 'মশা নিয়ে একটা শর্ট', True, 'right', 'pop-medium-in')
    bubble(0.9, 830, 'রিসার্চ করে স্ক্রিপ্ট দিচ্ছি', False, 'left', 'pop-medium-bubble')
    def doc(im, d):
        card(im, (100, 1020, 720, 1210), 44)
        glyph(ImageDraw.Draw(im), 'doc', 190, 1115, 90)
        text(im, 270, 1105, 'script.txt', 48, 700)
        text(im, 270, 1170, 'সোর্সসহ', 38, 500, SOFT)
    sc.add(1.4, 'rise', doc, 'bookOpen', -8)
    bubble(1.9, 1270, 'এই নিন voice.wav', True, 'right', 'pop-medium-in')
    return sc


def render_bar():
    sc = Scene(2.6)
    title(sc, 'ভিডিও', 'তৈরি হচ্ছে')
    def phone(im, d):
        card(im, (290, 600, 790, 1490), 70, INK, alpha=100)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((308, 618, 772, 1472), 54, fill=(250, 248, 244))
        d.rounded_rectangle((470, 636, 610, 672), 18, fill=INK)
    sc.add(0.25, 'rise', phone, 'whoosh-medium-soft', float_=False)
    def prog(im, d, t):
        u = ease((t - 0.6) / 1.4)
        for i, col in enumerate(((186, 222, 244), (255, 215, 130), (170, 220, 205))):
            if u > (i + 1) * .25:
                d.rounded_rectangle((350, 740 + i * 190, 730, 900 + i * 190), 36, fill=col)
        d.rounded_rectangle((350, 1350, 730, 1384), 17, fill=(228, 228, 232))
        d.rounded_rectangle((350, 1350, 350 + max(34, 380 * u), 1384), 17, fill=GREEN)
        text(im, 540, 1440, f'{int(u * 100)}%', 46, 700, INK, 'm')
    sc.live(prog)
    sc.cue(0.6, 'data-progress-long', -13)
    for i in range(3):
        sc.cue(0.6 + 0.3 * (i + 1), 'pop-small-in', -10)
    sc.cue(2.0, 'notification-success-clear', -10)
    return sc


def review():
    sc = Scene(2.6)
    title(sc, 'দেওয়ার আগে', 'প্রতিটা ফ্রেম চেক')
    for i in range(9):
        x, y = 150 + (i % 3) * 270, 640 + (i // 3) * 300
        def draw(im, d, x=x, y=y, i=i):
            card(im, (x, y, x + 240, y + 270), 30, alpha=50, dx=10, dy=18, blur=20)
            d = ImageDraw.Draw(im)
            col = ((186, 222, 244), (255, 215, 130), (170, 220, 205), (244, 194, 184))[i % 4]
            d.rounded_rectangle((x + 24, y + 24, x + 216, y + 180), 22, fill=col)
            d.rounded_rectangle((x + 40, y + 210, x + 200 - (i % 3) * 30, y + 236), 13, fill=LINE)
        sc.add(0.3 + i * 0.05, 'pop', draw, 'click-tap-soft', -14, float_=False)
    def scan(im, d, t):
        n = int(clamp((t - 0.95) / 1.3) * 9)
        for i in range(n):
            glyph(d, 'check', 340 + (i % 3) * 270, 680 + (i // 3) * 300, 66, GREEN)
    sc.live(scan)
    for i in range(9):
        sc.cue(0.95 + (i + 1) * 1.3 / 9, 'click-toggle-on-soft', -11)
    return sc


def comment():
    sc = Scene(3.4)
    title(sc, 'লিঙ্ক চাই?', 'কমেন্টে লিখুন')
    box(sc, 0.3, (100, 720, 980, 980))
    def typing(im, d, t):
        word = 'repo'
        n = int(clamp((t - 0.9) / 0.6) * 4 + 0.001)
        d.ellipse((150, 800, 250, 900), fill=(226, 226, 230))
        text(im, 290, 875, word[:n] or 'Add a comment…', 70 if n else 48, 700 if n else 400, INK if n else FAINT)
        if t < 2.4 and int(t * 2.5) % 2 == 0:
            cx = 292 + (width(word[:n], 70, 700) if n else 0)
            d.line((cx, 815, cx, 885), fill=INK, width=4)
        press = 1 - 0.18 * max(0, 1 - abs(t - 2.35) / 0.14)
        r = 56 * press
        d.ellipse((880 - r, 850 - r, 880 + r, 850 + r), fill=GREEN if n == 4 else (170, 210, 204))
        d.line((880, 876, 880, 826), fill=WHITE, width=9)
        d.line([(856, 850), (880, 824), (904, 850)], fill=WHITE, width=9, joint='curve')
    sc.live(typing)
    sc.live(lambda im, d, t: mac_click(im, t, 1.55, 2.35, (420, 1500), (884, 856)))
    for i, k in enumerate(('keyboard-letter-medium', 'keyboard-letter-soft', 'keyboard-letter-firm', 'keyboard-letter-medium')):
        sc.cue(0.9 + (i + 1) * 0.15, k, -5)
    sc.cue(2.35, 'click-mouse-firm', -4)
    def big(im, d):
        pill(im, 540, 1220, 'repo', 170, INK, padx=90)
    sc.add(2.5, 'pop', big, 'pop-large-in', -7)
    return sc


SCENES = [window, mosquito, heartbeat, quicksand, rails, pump, quiz, before_after, timeline, number, files, palette,
          steps, chat, render_bar, review, comment]


def mix(cues, dur, sfx_dir, out):
    sr = 48000
    lib = {os.path.splitext(f)[0]: os.path.join(r, f) for r, _, fs in os.walk(sfx_dir) for f in fs if f.endswith('.wav')}
    track = np.zeros((int(dur * sr) + sr, 2), np.float32)
    rnd = random.Random(1)
    for at, name, gain in cues:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', lib[name], '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.float32).reshape(-1, 2)
        if name.startswith('keyboard'):
            rate = rnd.uniform(.94, 1.07)
            idx = np.arange(0, len(a) - 1, rate)
            a = np.stack([np.interp(idx, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
        peak = np.abs(a).max() or 1
        a = a / peak * 10 ** ((gain + rnd.uniform(-1, 1)) / 20)
        i = max(0, int(at * sr))
        a = a[:len(track) - i]
        track[i:i + len(a)] += a
    track = np.clip(track[:int(dur * sr)] / max(1.0, np.abs(track).max() / 0.89), -1, 1)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((track * 32767).astype(np.int16).tobytes())


class Clip:
    """The prompt box clip as a scene."""
    def __init__(self):
        self.dur, self.sfx, self.frame = pb.DUR, [(t, n, -8) for t, n in pb.EVENTS], pb.frame


def reel(scenes, path, sfx_dir, fps=30, trans=0.4):
    starts, t0 = [], 0.0
    for s in scenes:
        starts.append(t0)
        t0 += s.dur
    cues = [(st + at, n, g) for s, st in zip(scenes, starts) for at, n, g in s.sfx]
    moves = ('whoosh-fast-soft', 'swipe-medium-soft', 'whoosh-medium-soft', 'swipe-fast-firm', 'swish-medium')
    cues += [(st - trans / 2, moves[i % len(moves)], -9) for i, st in enumerate(starts[1:])]
    with tempfile.TemporaryDirectory() as tmp:
        mix(cues, t0, sfx_dir, f'{tmp}/a.wav')
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(fps),
                              '-i', '-', '-i', f'{tmp}/a.wav', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-c:a', 'aac', '-b:a', '192k',
                              '-shortest', path], stdin=subprocess.PIPE)
        for f in range(int(t0 * fps)):
            t = f / fps
            i = max(k for k, st in enumerate(starts) if st <= t)
            local = t - starts[i]
            if i + 1 < len(scenes) and starts[i + 1] - t < trans / 2:
                frame = push(scenes[i].frame(local), scenes[i + 1].frame(0.0), (t - starts[i + 1] + trans / 2) / trans)
            elif i and local < trans / 2:
                frame = push(scenes[i - 1].frame(scenes[i - 1].dur), scenes[i].frame(local), 0.5 + local / trans)
            else:
                frame = scenes[i].frame(local)
            p.stdin.write(frame.tobytes())
        p.stdin.close()
        if p.wait():
            raise SystemExit('ffmpeg failed')
    print(len(cues), 'sound cues,', len({c[1] for c in cues}), 'different sounds,', round(t0, 1), 's')


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    scenes = [fn() for fn in SCENES]
    for i, (fn, s) in enumerate(zip(SCENES, scenes)):
        s.frame(s.dur - 0.05).convert('RGB').save(f'{out}/{i + 1:02d}-{fn.__name__.replace("_", "-")}.jpg', quality=90)
    if len(sys.argv) > 3:
        reel(scenes[:-1] + [Clip(), scenes[-1]], sys.argv[2], sys.argv[3])
