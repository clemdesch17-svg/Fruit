"""Couverture TikTok « Le coco qu'elle a jeté » — Partie N, à partir d'une image du rush.
Usage : python faire_cover.py <image_source> <N> <accroche> <sortie.png>"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
src, n, accroche, sortie = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
ANTON = "/home/user/Fruit/fruit-drama/assets/fonts/Anton-Regular.ttf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
W, H, DEC = 1080, 1920, 400
im = Image.open(src).convert("RGB")
fr = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
fr = ImageEnhance.Color(ImageEnhance.Contrast(fr).enhance(1.08)).enhance(1.15)
fond = fr.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
fond = ImageEnhance.Brightness(fond).enhance(0.55)
c = fond.copy(); c.paste(fr, (0, DEC))
# fondu entre le fond flou et l'image + assombrissement haut et bas
g = Image.new("L", (1, H))
for y in range(H):
    a = 0
    if y < DEC + 260: a = int(235 * min(1, max(0, (DEC + 260 - y) / 360)))
    if y > H - 520: a = max(a, int(225 * (y - (H - 520)) / 520))
    g.putpixel((0, y), a)
c = Image.composite(Image.new("RGB", (W, H), (12, 6, 4)), c, g.resize((W, H)))
c = c.convert("RGBA")

def texte3d(img, txt, taille, y, haut=(255, 196, 40), bas=(255, 110, 0), ep=14, prof=12):
    f = ImageFont.truetype(ANTON, taille)
    d = ImageDraw.Draw(img); l = d.textlength(txt, font=f); x = (W - l) / 2
    calque = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(calque)
    for k in range(prof, 0, -1):    # extrusion 3D
        dc.text((x + k * 0.6, y + k), txt, font=f, fill=(70, 25, 0, 255), stroke_width=ep, stroke_fill=(20, 8, 0, 255))
    dc.text((x, y), txt, font=f, fill=(0, 0, 0, 255), stroke_width=ep, stroke_fill=(15, 6, 0, 255))
    masque = Image.new("L", img.size, 0); ImageDraw.Draw(masque).text((x, y), txt, font=f, fill=255)
    bb = masque.getbbox(); grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    for yy in range(bb[1], bb[3] + 1):
        t = (yy - bb[1]) / max(1, bb[3] - bb[1])
        gd.line([(0, yy), (W, yy)], fill=tuple(int(haut[i] * (1 - t) + bas[i] * t) for i in range(3)) + (255,))
    calque.paste(grad, (0, 0), masque)
    hi = Image.new("L", img.size, 0); ImageDraw.Draw(hi).text((x, y - 4), txt, font=f, fill=110)
    hi = Image.composite(hi, Image.new("L", img.size, 0), masque).filter(ImageFilter.GaussianBlur(1))
    calque = Image.alpha_composite(calque, Image.merge("RGBA", [Image.new("L", img.size, 255)] * 3 + [Image.eval(hi, lambda v: v // 3)]))
    ombre = calque.split()[3].filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(Image.merge("RGBA", [Image.new("L", img.size, 0)] * 3 + [Image.eval(ombre, lambda v: v * 3 // 4)]), (8, 16))
    img.alpha_composite(calque)
    return x, l

texte3d(c, "LE COCO", 230, 40)
texte3d(c, "QU'ELLE A JETÉ", 150, 300)
# emoji coco
e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), "🥥", font=ImageFont.truetype(EMOJI, 109), embedded_color=True)
e = e.crop(e.getbbox()).resize((150, 150), Image.LANCZOS).rotate(-12, expand=True, resample=Image.BICUBIC)
c.alpha_composite(e, (W - 200, 40))
# ruban PARTIE N
rf = ImageFont.truetype(ANTON, 96); txt = f"PARTIE {n}"
d = ImageDraw.Draw(c); l = d.textlength(txt, font=rf); rw, rh = int(l + 140), 140; rx, ry = (W - rw) // 2, 520
rub = Image.new("RGBA", (rw + 120, rh + 30), (0, 0, 0, 0)); dr = ImageDraw.Draw(rub)
dr.polygon([(0, 30), (90, 30), (90, rh + 30), (0, rh + 30), (30, rh // 2 + 30)], fill=(150, 15, 25))
dr.polygon([(rw + 120, 30), (rw + 30, 30), (rw + 30, rh + 30), (rw + 120, rh + 30), (rw + 90, rh // 2 + 30)], fill=(150, 15, 25))
dr.rounded_rectangle([60, 0, rw + 60, rh], 18, fill=(225, 30, 45), outline=(20, 0, 0), width=6)
rub = rub.rotate(-3, expand=True, resample=Image.BICUBIC)
c.alpha_composite(rub, (rx - 60, ry - 10))
d = ImageDraw.Draw(c)
d.text(((W - l) / 2, ry + 8), txt, font=rf, fill=(255, 255, 255), stroke_width=6, stroke_fill=(30, 0, 0))
# accroche en bas
af = ImageFont.truetype(ANTON, 118); la = d.textlength(accroche, font=af)
if la > W - 80:
    af = ImageFont.truetype(ANTON, int(118 * (W - 80) / la)); la = d.textlength(accroche, font=af)
d.text(((W - la) / 2, H - 290), accroche, font=af, fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
c.convert("RGB").save(sortie, quality=95)
print(sortie)
