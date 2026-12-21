"""Blep Pet Supply logos: 2025 (retired) and 2026 (current), plus badge versions for photo overlays."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "logos-blep"
os.makedirs(OUT, exist_ok=True)
S = 4
GF = "/usr/share/fonts/truetype/google-fonts/"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
POP_B, POP_M = GF + "Poppins-Bold.ttf", GF + "Poppins-Medium.ttf"


def font(path, size):
    return ImageFont.truetype(path, size * S)


def face(d, cx, cy, u, line, tongue, tongue_line, eyes=True):
    """Nose, 'w' mouth and a tongue poking out. u is the unit size in px."""
    w = max(2, int(u * 0.16))
    if eyes:
        for sx in (-1, 1):
            ex = cx + sx * u * 1.25
            d.ellipse([ex - u * .22, cy - u * 1.15, ex + u * .22, cy - u * .55], fill=line)
    # tongue first so the mouth line sits on top of it
    tw, th = u * .62, u * 1.05
    ty = cy + u * .52
    d.rounded_rectangle([cx - tw / 2, ty, cx + tw / 2, ty + th], radius=tw / 2, fill=tongue)
    d.rectangle([cx - tw / 2, ty, cx + tw / 2, ty + tw / 2], fill=tongue)
    d.line([cx, ty + u * .1, cx, ty + th * .62], fill=tongue_line, width=max(2, w // 2))
    # mouth: two arcs
    r = u * .62
    for sx in (-1, 1):
        bx = cx + sx * r
        d.arc([bx - r, cy - r * .55, bx + r, cy + r * 1.05], start=0, end=180, fill=line, width=w)
    # nose
    n = u * .34
    d.polygon([(cx - n, cy - n * .9), (cx + n, cy - n * .9), (cx, cy + n * .35)], fill=line)
    d.line([cx, cy, cx, cy + u * .28], fill=line, width=w)


def save(im, name, w=1200):
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name))
    print(name, im.size)


W, H = 1200 * S, 360 * S
brown, cream, rose = (110, 72, 44, 255), (247, 238, 221, 255), (214, 120, 110, 255)
teal, coral, white, ink = (14, 124, 123, 255), (255, 122, 110, 255), (255, 255, 255, 255), (60, 60, 60, 255)


def old_mark(d, x0, y0, size):
    """Round brown badge with a cream ring and the face."""
    d.ellipse([x0, y0, x0 + size, y0 + size], fill=brown)
    m = size * .045
    d.ellipse([x0 + m, y0 + m, x0 + size - m, y0 + size - m], outline=cream, width=int(5 * S))
    face(d, x0 + size / 2, y0 + size * .47, size * .15, cream, rose, brown)


def new_mark(d, x0, y0, size):
    """Teal rounded tile with two ears: the tile is the head."""
    e = size * .30
    for sx in (0, 1):
        ax = x0 + (size * .12 if sx == 0 else size * .88 - e)
        d.polygon([(ax, y0 + size * .22), (ax + e, y0 + size * .22), (ax + (e * .2 if sx == 0 else e * .8), y0 - size * .06)], fill=teal)
    d.rounded_rectangle([x0, y0 + size * .08, x0 + size, y0 + size], radius=size * .24, fill=teal)
    face(d, x0 + size / 2, y0 + size * .52, size * .15, white, coral, (200, 70, 62, 255))


def old_text(d, x, y, big, small):
    d.text((x, y), "Blep", font=font(SERIF, big), fill=brown)
    d.text((x + 4 * S, y + big * S * 1.28), "PET SUPPLY CO.  ·  EST. 1998", font=font(SERIF, small), fill=brown)


def new_text(d, x, y, big, small):
    d.text((x, y), "blep", font=font(POP_B, big), fill=teal)
    d.text((x + 6 * S, y + big * S * 1.30), "pet supply", font=font(POP_M, small), fill=ink)


# 2025, transparent
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
old_mark(d, 20 * S, 20 * S, 320 * S); old_text(d, 384 * S, 44 * S, 128, 40)
save(im, "store-logo-2025.png")

# 2026, transparent
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
new_mark(d, 24 * S, 28 * S, 304 * S); new_text(d, 384 * S, 12 * S, 150, 54)
save(im, "store-logo-2026.png")

# badges: same marks on a pale pill, for laying over photos. Narrower, since the name is short.
BW = 880 * S
im = Image.new("RGBA", (BW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, BW - 1, H - 1], radius=60 * S, fill=(255, 255, 255, 238))
new_mark(d, 36 * S, 38 * S, 284 * S); new_text(d, 368 * S, 22 * S, 140, 50)
save(im, "store-logo-2026-badge.png", w=880)

BW2 = 1100 * S
im = Image.new("RGBA", (BW2, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, BW2 - 1, H - 1], radius=60 * S, fill=(247, 238, 221, 242))
old_mark(d, 30 * S, 30 * S, 300 * S); old_text(d, 366 * S, 52 * S, 118, 36)
save(im, "store-logo-2025-badge.png", w=1100)

# preview sheet
sheet = Image.new("RGB", (1300, 1180), (245, 245, 243)); y = 30
for n in ("store-logo-2025.png", "store-logo-2026.png"):
    l = Image.open(os.path.join(OUT, n)); sheet.paste(l, (50, y), l); y += 390
ph = Image.new("RGB", (1300, 400), (178, 140, 96)); sheet.paste(ph, (0, y - 20))
for i, n in enumerate(("store-logo-2025-badge.png", "store-logo-2026-badge.png")):
    l = Image.open(os.path.join(OUT, n))
    big = l.resize((int(l.width * .5), int(l.height * .5)), Image.LANCZOS); sheet.paste(big, (50 + i * 620, y + 20), big)
    sm = l.resize((int(l.width * .22), int(l.height * .22)), Image.LANCZOS); sheet.paste(sm, (50 + i * 620, y + 240), sm)
sheet.save(os.path.join(OUT, "_preview.png")); print("preview")
