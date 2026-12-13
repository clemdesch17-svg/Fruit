"""Étape 5 — sous-titres .ass mot par mot (brûlés au rendu).

    python3 tools/subs.py episodes/<serie>_<ep>

- Timestamps RÉELS des mots (faster-whisper, corrigeables dans work/edl.json → audio[].mots).
- 1-2 mots à la fois, MAJUSCULES, Anton blanc gras contour noir, centrés dans le tiers inférieur,
  hors zone UI TikTok (bas 20 %, droite 12 %).
- Mots-clés en jaune : serie.json "mots_cles" + noms des persos ("persos") + mots écrits en
  MAJUSCULES dans script.md + lexique d'insultes/émotions ci-dessous.
- Carton final « PARTIE N ? » sur la dernière réplique (serie.json/episode "fin_texte").
→ work/subs.ass
"""
import os
import re
import sys
import unicodedata

import fd
from edl import timeline

LEXIQUE = """bouffon minable merde chiottes gueule lâche menteur menteuse traître traîtresse nul nulle
honte idiot idiote crétin débile clochard pauvre voleur voleuse jamais adieu trahi trahie mort morte
police argent million millions villa piscine divorce vengeance pardon déteste
aime enceinte bébé virée viré fini finie perdu perdue preuve signé""".split()


def norm(m):
    m = unicodedata.normalize("NFD", m.lower())
    m = "".join(c for c in m if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", m)


def mots_cles(ep, conf):
    s = {norm(x) for x in LEXIQUE}
    s |= {norm(x) for x in conf.get("mots_cles", [])}
    s |= {norm(x) for x in conf.get("persos", [])}
    sc = os.path.join(ep, "script.md")
    if os.path.exists(sc):
        s |= {norm(x) for x in re.findall(r"\b[A-ZÀ-Ý]{3,}\b", open(sc).read())}
    s -= {norm(x) for x in conf.get("pas_mots_cles", [])}
    return s


def ass_t(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def affiche(m):
    m = m.upper().strip()
    return re.sub(r"[.,;:…]+$", "", m)


def main(ep):
    conf = fd.serie(ep)
    edl = fd.lire(ep, "edl.json")
    _, total = timeline(edl)
    rgb = conf.get("couleur_mots_cles", "#FFE500").lstrip("#")  # jaune vif par défaut
    bgr = (rgb[4:6] + rgb[2:4] + rgb[0:2]).upper()
    cles = mots_cles(ep, conf)
    y = int(conf.get("subs_y", 1480))
    taille = int(conf.get("subs_taille", 115))

    mots = []
    for seg in edl["audio"]:
        for m in seg["mots"]:
            if not (seg["s_in"] - 0.05 <= m["debut"] < seg["s_out"]):
                continue
            t0 = seg["t"] + m["debut"] - seg["s_in"]
            t1 = seg["t"] + min(m["fin"], seg["s_out"]) - seg["s_in"]
            mots.append([t0, t1, m["mot"]])
    mots.sort()

    groupes, i = [], 0
    while i < len(mots):
        g = [mots[i]]
        if i + 1 < len(mots):
            a, b = mots[i], mots[i + 1]
            court = len(affiche(a[2])) + len(affiche(b[2])) <= 11
            if court and b[0] - a[1] < 0.2 and not re.search(r"[.,!?;:…]$", a[2]):
                g.append(b)
        groupes.append(g)
        i += len(g)

    ev = []
    for k, g in enumerate(groupes):
        t0 = g[0][0]
        fin = g[-1][1] + 0.35
        if k + 1 < len(groupes):
            fin = min(fin, groupes[k + 1][0][0])
        fin = max(fin, t0 + 0.12)
        txt = []
        for _, _, m in g:
            mot = affiche(m)
            txt.append(f"{{\\c&H{bgr}&}}{mot}{{\\c&HFFFFFF&}}" if norm(m) in cles else mot)
        ev.append(f"Dialogue: 0,{ass_t(t0)},{ass_t(fin)},Sub,,0,0,0,,{' '.join(txt)}")

    fin_txt = conf.get("fin_texte", "PARTIE 2 ?")
    if fin_txt:
        t0 = max(0.0, total - float(conf.get("fin_duree", 1.6)))
        ev.append(f"Dialogue: 1,{ass_t(t0)},{ass_t(total + 0.1)},Fin,,0,0,0,,{{\\fad(80,0)}}{fin_txt}")

    police = os.path.join(fd.ASSETS, "fonts")
    entete = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {fd.W}
PlayResY: {fd.H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Anton,{taille},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,7,2,2,130,130,{fd.H - y},1
Style: Fin,Anton,130,&H00{bgr},&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,9,3,2,130,130,{fd.H - y + 190},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    p = os.path.join(ep, "work", "subs.ass")
    open(p, "w").write(entete + "\n".join(ev) + "\n")
    print(f"→ work/subs.ass : {len(ev)} sous-titres, {sum('{\\c' in e for e in ev)} avec mot-clé jaune "
          f"(police : {police})")


if __name__ == "__main__":
    main(fd.ep_dir(sys.argv[1]))
