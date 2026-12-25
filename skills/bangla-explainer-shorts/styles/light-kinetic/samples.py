"""Sample frames of the light-kinetic style. usage: python3 samples.py <out_dir>"""
import os, sys
from PIL import Image, ImageDraw
from kit import *
import prompt_box as pb

FRAMES = os.path.join(HERE, '..', '..', 'assets', 'frames')


def slop_card(img, box):
    card(img, box, 30)
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    text(img, (x0 + x1) / 2, y0 + 110, 'আজকের বিষয়', 52, 700, SOFT, 'm')
    for i in range(3):
        y = y0 + 190 + i * 76
        d.ellipse((x0 + 70, y - 10, x0 + 90, y + 10), fill=FAINT)
        d.rounded_rectangle((x0 + 120, y - 14, x1 - 90 - i * 70, y + 14), 14, fill=(222, 222, 226))
    d.rounded_rectangle((x0 + 70, y1 - 190, x1 - 70, y1 - 60), 20, fill=(232, 232, 236))


def hook():
    img = canvas()
    grid(img, W / 2, 660)
    slop_card(img, (180, 340, 900, 960))
    words(img, 1160, [('Claude', 68, 700), ('দিয়ে', 64, 500), ('ভিডিও', 72, 800)])
    words(img, 1260, [('বানাচ্ছেন?', 68, 500)])
    pill(img, W / 2, 1420, 'দেখতে স্লপি?', 82)
    return img


def shattered():
    img = canvas()
    slop_card(img, (180, 340, 900, 960))
    shatter(img, (180, 340, 900, 960))
    words(img, 1190, [('সেই', 64, 500), ('একই', 76, 800), ('স্লাইড,', 64, 500)])
    words(img, 1290, [('সেই', 64, 500), ('একই', 76, 800), ('সাউন্ড', 64, 500)])
    return img


def title():
    img = canvas()
    grid(img, W / 2, 1150)
    words(img, 420, [('একটা', 64, 500), ('স্কিল', 80, 800)])
    text(img, W / 2, 560, 'Bangla Explainer', 100, 800, INK, 'm')
    text(img, W / 2, 680, 'Shorts', 100, 800, INK, 'm')
    d = ImageDraw.Draw(img)
    d.line((540, 1030, 540, 1500), fill=(130, 130, 136), width=6)
    disc(img, 540, 1010, 130, 'claude', CLAY)
    disc(img, 540, 1640, 260, 'github', INK, 0.62)
    return img


def ring():
    img = canvas()
    grid(img, W / 2, 1060, 520)
    words(img, 380, [('টপিক', 80, 800), ('থেকে', 60, 500)])
    words(img, 500, [('পুরো', 60, 500), ('ভিডিও', 96, 800)])
    d = ImageDraw.Draw(img)
    cx, cy, r = 540, 1110, 360
    for a in range(0, 360, 6):
        d.arc((cx - r, cy - r, cx + r, cy + r), a, a + 3, fill=(150, 150, 156), width=4)
    for i, (k, label) in enumerate([('search', 'রিসার্চ'), ('doc', 'স্ক্রিপ্ট'), ('mic', 'ভয়েস'), ('pen', 'সিন'), ('cc', 'ক্যাপশন'), ('wave', 'সাউন্ড')]):
        a = math.radians(-90 + i * 60)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        disc(img, x, y, 92)
        glyph(ImageDraw.Draw(img), k, x, y, 70)
        text(img, x, y + 156, label, 40, 700, INK, 'm')
    return img


def script_card():
    img = canvas()
    card(img, (100, 320, 980, 1300), 40)
    d = ImageDraw.Draw(img)
    text(img, 160, 420, 'টাইটেল', 34, 700, ACCENT)
    text(img, 160, 494, 'বিমানের জানালা গোল কেন?', 52, 800)
    d.line((160, 540, 920, 540), fill=(232, 232, 236), width=3)
    for i, lines in enumerate((('বিমানে আপনার পাশের জানালাটা যদি', 'চৌকো হতো, সাহস করে বসতেন?'),
                               ('উনিশশো চুয়ান্ন সালে প্রথম যাত্রীবাহী', 'জেট দুইবার মাঝ আকাশে ভেঙে পড়ল।'))):
        y = 620 + i * 250
        d.rounded_rectangle((160, y - 40, 310, y + 14), 16, fill=(236, 244, 243))
        text(img, 235, y, f'ব্লক {"১২"[i]}', 30, 700, ACCENT, 'm')
        for j, s in enumerate(lines):
            text(img, 160, y + 80 + j * 62, s, 40, 500)
    text(img, 160, 1150, 'সোর্স', 34, 700, SOFT)
    for j in range(2):
        y = 1194 + j * 46
        d.rounded_rectangle((160, y, 700 - j * 110, y + 18), 9, fill=(222, 222, 226))
    words(img, 1520, [('সোর্সসহ', 66, 500), ('স্ক্রিপ্ট', 80, 800)])
    return img


def voice():
    img = canvas()
    grid(img, W / 2, 820)
    words(img, 420, [('আপনি', 64, 500), ('দিন', 64, 500)])
    words(img, 540, [('ভয়েস', 96, 800), ('আর', 60, 500), ('SRT', 96, 800)])
    for i, (name, kind) in enumerate((('voice.wav', 'wave'), ('voice.srt', 'cc'))):
        y = 720 + i * 330
        card(img, (130, y, 950, y + 250), 40)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((180, y + 65, 300, y + 185), 30, fill=(238, 238, 241))
        glyph(d, kind, 240, y + 125, 66)
        text(img, 350, y + 112, name, 48, 700)
        if i == 0:
            for k in range(38):
                h = 8 + 30 * abs(math.sin(k * 1.7) * math.sin(k * .31 + .4))
                x = 354 + k * 14
                d.line((x, y + 172 - h, x, y + 172 + h), fill=ACCENT if k < 24 else (204, 204, 210), width=7)
        else:
            text(img, 350, y + 184, '00:00:00,000 --> 00:00:03,200', 32, 500, SOFT)
    return img


def phones():
    img = canvas()
    words(img, 320, [('এই', 60, 500), ('স্টাইলে', 60, 500), ('বানানো', 72, 800)])
    words(img, 430, [('আসল', 72, 800), ('ভিডিও', 60, 500)])
    for x, y, name in ((60, 640, 'mechanism-cutaway-arrows'), (715, 640, 'quiz-countdown-window'), (355, 560, 'hook-choice-window')):
        w, h = 305 if x != 355 else 370, 0
        src = Image.open(f'{FRAMES}/{name}.jpg').convert('RGBA')
        h = int(w * src.height / src.width)
        card(img, (x, y, x + w, y + h), 46, fill=INK, alpha=90)
        src = src.resize((w - 20, h - 20), Image.LANCZOS)
        mask = Image.new('L', src.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, src.width - 1, src.height - 1), 36, fill=255)
        img.paste(src, (x + 10, y + 10), mask)
    words(img, 1500, [('নতুন', 56, 500), ('টপিক,', 66, 800), ('নতুন', 56, 500), ('সিন', 66, 800)])
    return img


def checklist():
    img = canvas()
    words(img, 420, [('ভিডিওতে', 64, 500), ('থাকছে', 80, 800)])
    d = ImageDraw.Draw(img)
    for i, (k, s) in enumerate((('pen', 'টপিক মিলিয়ে আঁকা সিন'), ('cc', 'শব্দে শব্দে বাংলা ক্যাপশন'),
                                ('search', 'মাঝখানে একটা কুইজ'), ('wave', 'সিন মিলিয়ে সাউন্ড ইফেক্টস'), ('check', 'নিজে রিভিউ করে ডেলিভারি'))):
        y = 620 + i * 180
        card(img, (130, y, 950, y + 140), 40, alpha=46, dx=16, dy=24, blur=26)
        d = ImageDraw.Draw(img)
        glyph(d, k, 214, y + 70, 56, ACCENT if k == 'check' else INK)
        text(img, 290, y + 88, s, 46, 700)
    return img


def sound():
    img = canvas()
    words(img, 420, [('প্রতিটা', 60, 500), ('সিনে', 72, 800)])
    words(img, 540, [('মিলিয়ে', 60, 500), ('সাউন্ড', 96, 800)])
    card(img, (70, 720, 1010, 1320), 40)
    d = ImageDraw.Draw(img)
    rows = (('whoosh', 'সিন চেঞ্জ', 0.02, .24), ('pop', 'কার্ড আসা', .30, .12), ('glass', 'ভেঙে পড়া', .50, .22),
            ('keyboard', 'টাইপ করা', .26, .40), ('riser', 'রিভিলের আগে', .58, .34))
    for i, (name, label, a, w) in enumerate(rows):
        y = 790 + i * 104
        text(img, 120, y + 22, label, 34, 700)
        x = 360 + a * 590
        d.rounded_rectangle((360, y + 4, 950, y + 12), 4, fill=(234, 234, 238))
        d.rounded_rectangle((x, y - 24, x + max(w * 590, 150), y + 40), 20, fill=INK if name != 'glass' else ACCENT)
        text(img, x + max(w * 590, 150) / 2, y + 20, name, 30, 700, CARD, 'm')
    d.line((650, 750, 650, 1290), fill=CLAY, width=5)
    d.ellipse((636, 736, 664, 764), fill=CLAY)
    words(img, 1500, [('CC0', 66, 800), ('সাউন্ড,', 56, 500), ('রেপোতেই', 56, 500)])
    return img


def install():
    img = canvas()
    grid(img, W / 2, 900)
    words(img, 500, [('বসাতে', 64, 500), ('এক', 80, 800), ('লাইন', 80, 800)])
    card(img, (60, 720, 1020, 1150), 40, fill=(30, 30, 33))
    d = ImageDraw.Draw(img)
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse((110 + i * 46, 772, 136 + i * 46, 798), fill=c)
    text(img, 110, 920, '$ npx skills add ashikurrahmanminha/', 46, 500, (236, 236, 240))
    text(img, 164, 996, 'bangla-explainer-shorts-skill', 46, 700, (110, 214, 196))
    d.rectangle((164, 1040, 190, 1092), fill=(236, 236, 240))
    return img


def free():
    img = canvas()
    grid(img, W / 2, 960)
    words(img, 700, [('স্কিলটা', 72, 500), ('ফ্রি', 110, 800)])
    card(img, (250, 860, 830, 1070), 34, fill=INK, alpha=110)
    paste(img, svg_icon('github', 110, CARD), 370, 965)
    text(img, 460, 1000, 'GitHub', 100, 800, CARD)
    words(img, 1280, [('MIT', 56, 800), ('লাইসেন্স', 56, 500)])
    return img


def cta():
    img = canvas()
    grid(img, W / 2, 1020)
    words(img, 520, [('কমেন্টে', 72, 500), ('লিখুন', 72, 500)])
    text(img, W / 2, 700, '“repo”', 150, 800, INK, 'm')
    card(img, (130, 850, 950, 1060), 46)
    d = ImageDraw.Draw(img)
    d.ellipse((180, 905, 280, 1005), fill=(226, 226, 230))
    text(img, 320, 975, 'repo', 60, 700)
    d.ellipse((820, 910, 910, 1000), fill=ACCENT)
    d.line((865, 978, 865, 932), fill=CARD, width=7)
    d.line([(845, 952), (865, 931), (885, 952)], fill=CARD, width=7, joint='curve')
    words(img, 1280, [('লিঙ্ক', 80, 800), ('পাঠিয়ে', 64, 500), ('দেব', 64, 500)])
    return img


SAMPLES = [('01-hook', hook), ('02-shatter', shattered), ('03-title', title), ('04-ring', ring),
           ('05-prompt-slash', lambda: pb.frame(pb.T_PICK - 0.05)), ('06-prompt-typed', lambda: pb.frame(pb.T_SEND - 0.1)),
           ('07-script', script_card), ('08-voice', voice), ('09-real-frames', phones), ('10-checklist', checklist),
           ('11-sound', sound), ('12-install', install), ('13-free', free), ('14-comment', cta)]

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, fn in SAMPLES:
        fn().convert('RGB').save(f'{out}/{name}.jpg', quality=88)
        print(name)
