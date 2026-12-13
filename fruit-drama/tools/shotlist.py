"""Liste des clips à générer dans Grok Imagine à partir de script.md (§5).

    python3 tools/shotlist.py episodes/<serie>_<ep>

Règles :
  - 1 clip = 1 réplique OU 1 action ; durée demandée à Grok 3-6 s (on en garde 1,5-3 s) ;
  - réplique ≤ 10 mots (≈ 2,5 mots/s) : au-delà elle est coupée en plusieurs clips ;
  - réplique importante (« !PERSO: … ») → 3 clips : le perso qui parle (serré), la réaction
    de l'autre (serré, muet), un plan large ou un insert ;
  - chaque prompt impose le démarrage immédiat, pas de zoom lent, pas de pause finale ;
  - cible pour ~90 s : 35-50 clips.
serie.json peut donner "persos_visuel": {"PATO": "description EN"} et "voix": {"PATO": "…"} :
ils sont copiés dans les prompts. → out/shotlist.md
"""
import math
import os
import re
import sys

import fd
import script as scr

ANTI_MORT = ("Action starts immediately at frame 1, character already mid-motion, dialogue starts within "
             "the first 0.3 seconds, static camera or fast camera move only, no slow zoom, "
             "no idle pause at the end.")
UNE_VOIX = ("Only {perso} speaks, exactly this line, said once, nothing before or after; every other "
            "character keeps the mouth closed. Real human voice acting, loud and clear, every syllable "
            "distinct, never robotic. Mouth opens and closes on every syllable, hands never touch the mouth.")
MUET = "Nobody speaks: no dialogue, mouths closed, only natural sound."


def morceaux(texte, n_max=10):
    """Coupe une réplique en morceaux ≤ n_max mots, sur la ponctuation la plus proche de l'équilibre."""
    mots = texte.split()
    if len(mots) <= n_max:
        return [texte]
    n = math.ceil(len(mots) / n_max)
    coupes, debut = [], 0
    for k in range(1, n):
        ideal = round(len(mots) * k / n)
        cands = [i for i in range(max(debut + 2, ideal - 3), min(len(mots) - 1, ideal + 3) + 1)
                 if re.search(r"[.!?,;…]$", mots[i - 1]) and i - debut <= n_max]
        i = min(cands, key=lambda i: abs(i - ideal)) if cands else ideal
        coupes.append(i)
        debut = i
    bornes = [0] + coupes + [len(mots)]
    return [" ".join(mots[a:b]) for a, b in zip(bornes, bornes[1:])]


def duree_grok(nb_mots):
    return int(min(6, max(3, math.ceil(nb_mots / 2.5 + 1.2))))


def main(ep):
    conf = fd.serie(ep)
    sc = os.path.join(ep, "script.md")
    if not os.path.exists(sc):
        sys.exit("script.md manquant (format : voir tools/script.py)")
    items = scr.lire(sc)
    vis = conf.get("persos_visuel", {})
    voix = conf.get("voix", {})
    persos = [it["perso"] for it in items if it["type"] == "replique"]
    clips = []

    def autre(p):
        return next((x for x in reversed(persos[:]) if x != p), "the other character")

    def ajoute(**k):
        clips.append(k)

    for it in items:
        lieu = it["scene"]["lieu"] or "same set as previous clip"
        if it["type"] != "replique":
            cadre = {"action": "medium shot, fast handheld follow", "reaction": "close-up on the face",
                     "insert": "extreme close-up insert", "large": "wide shot showing the whole set"}[it["type"]]
            d = 3 if it["type"] in ("action", "insert") else 4
            ajoute(type=it["type"], perso="", texte=it["texte"], duree=d, cadre=cadre, lieu=lieu,
                   prompt=f"{cadre.capitalize()}, {lieu}. {it['texte']}. {MUET} {ANTI_MORT}")
            continue
        p = it["perso"]
        bouts = morceaux(it["texte"])
        for i, b in enumerate(bouts):
            n = len(b.split())
            d = duree_grok(n)
            cadre = "close-up of {p}, head and shoulders, mouth clearly visible" if (it["important"] or i % 2 == 0) \
                else "medium shot of {p} from the waist up"
            cadre = cadre.format(p=p)
            v = f" Voice: {voix[p]}." if p in voix else ""
            desc = f" {p}: {vis[p]}." if p in vis else ""
            ajoute(type="réplique" + (" ★" if it["important"] else ""), perso=p, texte=b, duree=d, cadre=cadre,
                   lieu=lieu, prompt=(f"{cadre[0].upper() + cadre[1:]}, {lieu}.{desc} {p} says in French: « {b} »"
                                      f" — the sentence lasts about {max(1.5, n / 2.5):.1f} seconds and fills the clip."
                                      f"{v} {UNE_VOIX.format(perso=p)} {ANTI_MORT}"))
            if it["important"]:
                o = autre(p)
                ajoute(type="réaction ★", perso=o, texte=f"(réagit à « {b} »)", duree=4,
                       cadre="close-up on the face", lieu=lieu,
                       prompt=(f"Close-up on {o}'s face, {lieu}, listening to {p} off-screen and reacting strongly "
                               f"(shock, anger or hurt) with a clear facial expression change in the first second. "
                               f"{MUET} {ANTI_MORT}"))
                ajoute(type="large/insert ★", perso="", texte=f"(plan large ou insert pendant « {b} »)", duree=3,
                       cadre="wide shot or insert", lieu=lieu,
                       prompt=(f"Wide shot of {p} and {o} in {lieu}, or an insert on hands/object/feet that "
                               f"tells the moment. Clear body movement from frame 1. {MUET} {ANTI_MORT}"))

    total_garde = sum(2.2 if c["type"].startswith("réplique") else 1.2 for c in clips)
    L = [f"# Shotlist Grok — {os.path.basename(ep)}", "",
         f"**{len(clips)} clips à générer** (cible 35-50 pour ~90 s) · durée montée estimée ≈ {total_garde:.0f} s", "",
         "Nomme les fichiers dans l'ordre : `clips/01.mp4`, `02.mp4`… (l'ordre = l'histoire).", "",
         "Règles rappelées : 1 clip = 1 réplique OU 1 action · ≤ 10 mots · 3-6 s · un seul perso parle · "
         "pas de zoom lent · pas de pause à la fin.", ""]
    if len(clips) < 35:
        L += [f"⚠ Seulement {len(clips)} clips : ajoute des `[REACTION]`, `[INSERT]`, `[LARGE]` ou marque plus de "
              f"répliques importantes avec `!` pour arriver à 35-50.", ""]
    if len(clips) > 50:
        L += [f"⚠ {len(clips)} clips : l'épisode dépassera sans doute 100 s, resserre le script.", ""]
    L += ["| # | type | perso | durée Grok | cadrage | réplique / action |", "|---|---|---|---|---|---|"]
    for i, c in enumerate(clips, 1):
        L.append(f"| {i:02d} | {c['type']} | {c['perso']} | {c['duree']} s | {c['cadre']} | {c['texte']} |")
    L += ["", "## Prompts", ""]
    for i, c in enumerate(clips, 1):
        L += [f"### {i:02d} — {c['type']} {c['perso']} ({c['duree']} s)", "", "```", c["prompt"], "```", ""]
    out = os.path.join(ep, "out", "shotlist.md")
    open(out, "w").write("\n".join(L))
    print(f"→ out/shotlist.md : {len(clips)} clips (≈ {total_garde:.0f} s montés)")


if __name__ == "__main__":
    main(fd.ep_dir(sys.argv[1]))
