import sys, os
from PIL import Image, ImageDraw, ImageFont
D = './'
FONT = 'Montserrat-Bold.ttf'  # any bold font file (Montserrat Bold is free, OFL)
W, H = 1080, 1920
words = [("In",0.3),("this",0.42),("town,",0.6),("every",1.34),("time",1.54),("you",1.8),("crack,",1.98),("you",2.4),("get",2.42),("one",2.56),("dollar.",2.76),
         ("Fox",3.487),("is",3.787),("a",4.007),("billionaire.",4.147),
         ("She",7.151),("cracks",7.311),("all",7.591),("the",7.791),("time,",7.911),("every",8.511),("day.",8.711),("Her",9.478),("neighbors",9.618),("complain.",9.938)]
ends = [0.96, None, None, None, None, None, 2.3, None, None, None, 3.2, None, None, None, 4.75, None, None, None, None, 8.4, None, 9.3, None, None, 10.0]
KEY = {'crack', 'cracks', 'dollar', 'billionaire', 'fox', 'neighbors', 'one'}
cracks = [5.052, 5.572, 5.912]
chings = [2.787, 6.851, 8.151, 8.851]
def label(txt, size, fill, stroke=10, rot=0):
    f = ImageFont.truetype(FONT, size)
    bb = f.getbbox(txt, stroke_width=stroke)
    im = Image.new('RGBA', (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1] + 6), txt, font=f, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
    d.text((20 - bb[0], 20 - bb[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return im.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else im
def put(base, im, cx, cy, s=1.0, alpha=1.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if alpha < 1: im.putalpha(im.getchannel('A').point(lambda a: int(a * alpha)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def pop(dt):
    fr = dt * 30
    return 0.55 + 0.6 * fr / 2 if fr < 2 else (1.15 - 0.15 * (fr - 2) / 2 if fr < 4 else 1.0)
os.makedirs(D + 'final', exist_ok=True)
a, b = int(sys.argv[1]), int(sys.argv[2])
for i in range(a, b + 1):
    src = f'{D}frames/{i:04d}.jpg'
    if not os.path.exists(src): continue
    t = (i - 1) / 30
    im = Image.open(src).convert('RGBA').resize((W, H), Image.LANCZOS)
    for k, (w, t0) in enumerate(words):
        t1 = ends[k] if ends[k] else words[k + 1][1]
        if t0 <= t < t1:
            clean = w.strip('.,').lower(); keyw = clean in KEY
            put(im, label(clean, 118 if keyw else 100, (255, 222, 30, 255) if keyw else (255, 255, 255, 255)), W / 2, H * 0.66, pop(t - t0))
    for k, tc in enumerate(cracks):
        if tc <= t < tc + 0.45:
            put(im, label('CRACK!', 210, (255, 222, 30, 255), 16, (-9, 8, -5)[k]), W / 2 + (-60, 70, 0)[k], H * (0.34, 0.42, 0.37)[k], pop(t - tc) * (1.0, 1.05, 1.2)[k])
    for tc in chings + cracks:
        if tc <= t < tc + 0.6:
            u = (t - tc) / 0.6
            put(im, label('+$1', 130, (60, 255, 110, 255), 11, -8), W * 0.76, H * (0.3 - 0.07 * u), pop(t - tc), 1.0 if u < 0.6 else 1 - (u - 0.6) / 0.4)
    im.convert('RGB').save(f'{D}final/{i:04d}.jpg', quality=93)
print('post done', a, b)
