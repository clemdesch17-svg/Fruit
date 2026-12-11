"""Retouches P1 sur les rushes (résolution source 704x1280) avant montage :
- C02 : flou doux sur le paquet de chips à fausses lettres (bas gauche)
- C05 : bannière de notification « Pino 🍍 : ton +1 est confirmé 😘 » au-dessus du téléphone (dès 6,3 s)
- C08 : flou doux sur la caisse « ABSCOLITER » + carte nom « M. PRUNEAU » posée dessus
Sorties : rushes/C02_net.mp4, rushes/C05_notif.mp4, rushes/C08_net.mp4"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ICI, "rushes"); O = os.path.join(ICI, "assets", "overlays")
W, H = 704, 1280
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; INTER = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
ANTON = os.path.join(ICI, "..", "..", "..", "..", "assets", "fonts", "Anton-Regular.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def masque(nom, x0, y0, x1, y1, plume):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(plume)); p = os.path.join(O, nom); m.save(p); return p

def emoji(ch, taille):
    f = ImageFont.truetype(EMOJI, 109); im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    return im.crop(im.getbbox()).resize((taille, taille), Image.LANCZOS)

def notif():
    w, h = 600, 128; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(245, 245, 247, 240))
    d.rounded_rectangle([20, 24, 100, 104], 20, fill=(255, 196, 0, 255))      # icône messagerie
    im.alpha_composite(emoji("🍍", 56), (32, 36))
    fb, fr = ImageFont.truetype(INTER_B, 30), ImageFont.truetype(INTER, 30)
    d.text((120, 22), "Pino", font=fb, fill=(20, 20, 20)); bw = d.textlength("Pino ", font=fb)
    im.alpha_composite(emoji("🍍", 30), (int(120 + bw), 25))
    d.text((w - 130, 26), "maintenant", font=ImageFont.truetype(INTER, 22), fill=(120, 120, 120))
    t = "ton +1 est confirmé "; d.text((120, 66), t, font=fr, fill=(40, 40, 40))
    im.alpha_composite(emoji("😘", 32), (int(120 + d.textlength(t, font=fr)), 68))
    p = os.path.join(O, "notif_pino.png"); im.save(p); return p

def carte():
    w, h = 300, 96; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=(15, 10, 25, 215))
    d.rectangle([0, 14, 8, h - 14], fill=(142, 91, 168, 255))
    d.text((24, 6), "M. PRUNEAU", font=ImageFont.truetype(ANTON, 46), fill=(255, 255, 255))
    d.text((26, 62), "Directeur général de Pulpéa", font=ImageFont.truetype(INTER, 19), fill=(210, 190, 230))
    p = os.path.join(O, "carte_pruneau.png"); im.save(p); return p

def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy"]

os.makedirs(O, exist_ok=True)
m2 = masque("masque_C02.png", -40, 1000, 150, 1320, 28)
ff("-i", f"{R}/C02.mp4", "-loop", "1", "-i", m2, "-filter_complex",
   "[0:v]split[a][b];[b]gblur=sigma=22[bb];[1:v]format=gray[m];[bb][m]alphamerge[f];[a][f]overlay=shortest=1:format=auto[v]",
   "-map", "[v]", "-map", "0:a", *ENC, f"{R}/C02_net.mp4")
n = notif()
ff("-i", f"{R}/C05.mp4", "-loop", "1", "-i", n, "-filter_complex",
   "[1:v]format=rgba,fade=t=in:st=6.3:d=0.2:alpha=1[n];[0:v][n]overlay=x=(W-w)/2:y=760:shortest=1:enable='gte(t,6.3)'[v]",
   "-map", "[v]", "-map", "0:a", *ENC, f"{R}/C05_notif.mp4")
m8 = masque("masque_C08.png", -40, 850, 260, 1320, 35); c = carte()
ff("-i", f"{R}/C08.mp4", "-loop", "1", "-i", m8, "-loop", "1", "-i", c, "-filter_complex",
   "[0:v]split[a][b];[b]gblur=sigma=30[bb];[1:v]format=gray[m];[bb][m]alphamerge[f];[a][f]overlay=shortest=1:format=auto[v0];"
   "[2:v]format=rgba,fade=t=in:st=0.4:d=0.25:alpha=1[c];[v0][c]overlay=x=24:y=1010:shortest=1:enable='gte(t,0.4)'[v]",
   "-map", "[v]", "-map", "0:a", *ENC, f"{R}/C08_net.mp4")
print("ok")
