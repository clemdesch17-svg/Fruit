"""Étape 7 — contrôle qualité obligatoire du final.mp4.

    python3 tools/qa.py episodes/<serie>_<ep>

Mesure out/final.mp4 (ffmpeg : coupes, silences, loudness), compare aux cibles §4, vérifie les
plans quasi identiques consécutifs, fait la planche contact (1 image / 1,5 s) et liste les
clips à regénérer. → out/rapport.md + out/planche.jpg. Code retour 1 si une cible est ratée :
dans ce cas on corrige l'EDL et on re-rend, on NE LIVRE PAS.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

import fd
from edl import timeline

CIBLES = {"duree": (80, 100), "plans_min": 45, "moyenne": (1.5, 2.2), "plan_max": 4.0,
          "silences": 0, "lufs": (-15, -13), "identiques": 0, "premier_mot": 0.5}


def image(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1",
                          "-vf", "scale=36:64,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).astype(np.float32) if raw else None


def main(ep):
    conf = fd.serie(ep)
    cib = {**CIBLES, **conf.get("cibles_qa", {})}
    final = os.path.join(ep, "out", "final.mp4")
    if not os.path.exists(final):
        sys.exit("out/final.mp4 manquant : lance render")
    edl = fd.lire(ep, "edl.json")
    tp, total_edl = timeline(edl)
    clips = {c["id"]: c for c in fd.lire(ep, "analyse.json")["clips"]}
    duree = float(fd.ffprobe(final)["format"]["duration"])

    # coupes détectées (contrôle croisé avec l'EDL)
    r = fd.run(["ffmpeg", "-i", final, "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"])
    coupes_det = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    # silences
    r = fd.run(["ffmpeg", "-i", final, "-af", "silencedetect=n=-35dB:d=0.25", "-vn", "-f", "null", "-"])
    deb = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    silences = [(a, (fin[i] if i < len(fin) else duree)) for i, a in enumerate(deb)]
    # loudness
    r = fd.run(["ffmpeg", "-i", final, "-af", "loudnorm=print_format=json", "-vn", "-f", "null", "-"])
    ln = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
    lufs, tpk = float(ln["input_i"]), float(ln["input_tp"])

    plans = edl["plans"]
    d = [p["duree"] for p in plans]
    moy = duree / len(plans)
    # plans quasi identiques consécutifs (image au milieu de chaque plan)
    imgs = [image(final, tp[p["n"]] + p["duree"] / 2) for p in plans]
    identiques = []
    for k in range(1, len(plans)):
        a, b = imgs[k - 1], imgs[k]
        if a is None or b is None:
            continue
        diff = float(np.mean(np.abs(a - b)))
        meme = plans[k]["clip"] == plans[k - 1]["clip"] and plans[k]["punch"] == plans[k - 1]["punch"]
        if diff < 6 or meme:
            identiques.append((plans[k - 1]["n"], plans[k]["n"], round(diff, 1)))
    # premier mot
    premiers = [a["t"] + m["debut"] - a["s_in"] for a in edl["audio"] for m in a["mots"]
                if a["s_in"] - 0.05 <= m["debut"] < a["s_out"]]
    premier = min(premiers) if premiers else 99

    res = [
        ("Durée totale", f"{duree:.1f} s", f"{cib['duree'][0]}–{cib['duree'][1]} s",
         cib["duree"][0] <= duree <= cib["duree"][1]),
        ("Nombre de plans", f"{len(plans)} (coupes détectées : {len(coupes_det)})", f"≥ {cib['plans_min']}",
         len(plans) >= cib["plans_min"]),
        ("Durée moyenne d'un plan", f"{moy:.2f} s", f"{cib['moyenne'][0]}–{cib['moyenne'][1]} s",
         cib["moyenne"][0] <= moy <= cib["moyenne"][1]),
        ("Plan le plus long", f"{max(d):.2f} s (n° {plans[int(np.argmax(d))]['n']})", f"≤ {cib['plan_max']} s",
         max(d) <= cib["plan_max"] + 0.04),
        ("Silences > 0,25 s (−35 dB)", f"{len(silences)}", "0", len(silences) <= cib["silences"]),
        ("Loudness intégrée", f"{lufs:.1f} LUFS (true peak {tpk:.1f} dB)", "−14 ± 1 LUFS, TP ≤ −1",
         cib["lufs"][0] <= lufs <= cib["lufs"][1] and tpk <= -0.9),
        ("Plans consécutifs quasi identiques", f"{len(identiques)}", "0", len(identiques) <= cib["identiques"]),
        ("Premier mot prononcé", f"{premier:.2f} s", f"< {cib['premier_mot']} s", premier < cib["premier_mot"]),
    ]
    ok = all(x[3] for x in res)

    # planche contact
    planche = os.path.join(ep, "out", "planche.jpg")
    n = int(duree / 1.5) + 1
    fd.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-vf",
            f"fps=1/1.5,scale=180:320,drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=18:fontcolor=white:"
            f"box=1:boxcolor=black@0.5,tile=10x{(n + 9) // 10}", "-frames:v", "1", "-q:v", "3", planche])

    # clips à regénérer
    utilises = {p["clip"] for p in plans}
    regen = []
    for cid, c in clips.items():
        raisons = []
        viv = c["vivant"][1] - c["vivant"][0]
        if cid not in utilises:
            raisons.append("non utilisé")
        if viv < 0.4 * c["duree"]:
            raisons.append(f"trop mort (seulement {viv:.1f} s vivantes sur {c['duree']:.1f} s)")
        zl = sum(z[1] - z[0] for z in c["zooms_lents"])
        if zl > 0.5 * c["duree"]:
            raisons.append(f"zoom lent sur {zl:.1f} s")
        flous = [m["mot"] for m in c["mots"] if m.get("p", 1) < 0.45]
        if len(flous) >= 2:
            raisons.append(f"voix peu claire (whisper hésite sur : {', '.join(flous[:5])})")
        if c.get("accord_script") is not None and c["mots"] and c["accord_script"] < 0.6:
            raisons.append(f"texte entendu loin du script (accord {c['accord_script']:.0%}) : « {c.get('entendu', '')[:80]} »")
        if c["type"] == "dialogue" and c["parole"] and c["parole"][1] - c["parole"][0] < 0.35 * c["duree"]:
            raisons.append("réplique trop courte pour la durée du clip (temps mort)")
        if raisons:
            regen.append((cid, raisons))
    desync = []
    for p in plans:
        if not p["role"].startswith("parle"):
            continue
        t = tp[p["n"]] + p["duree"] / 2
        for a in edl["audio"]:
            if a["bloc"] == p["bloc"] and a["clip"] == p["clip"]:
                ecart = p["v_in"] + t - tp[p["n"]] - (a["s_in"] + t - a["t"])
                if abs(ecart) > 0.02:
                    desync.append((p["n"], round(ecart, 3)))
    res.append(("Synchro lèvres (plans où le perso parle)", f"{len(desync)} plan(s) décalé(s)", "0", not desync))
    ok = ok and not desync
    alertes = [p for p in plans if p.get("alerte")]
    hors = [p for p in plans if p["v_in"] + p["duree"] > clips[p["clip"]]["duree"] + 0.05]

    L = [f"# Rapport QA — {os.path.basename(ep)}", "",
         f"**Verdict : {'✅ LIVRABLE' if ok else '❌ NON LIVRABLE — corriger puis re-rendre'}**", "",
         "| Mesure | Résultat | Cible | |", "|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {'✅' if v else '❌'} |" for a, b, c, v in res]
    L += ["", f"Planche contact : `out/planche.jpg` (1 image / 1,5 s). EDL : `out/edl.md`.", ""]
    son = os.path.join(ep, "work", "son.json")
    if os.path.exists(son):
        L += ["## Son", ""] + [f"- {x}" for x in json.load(open(son))["notes"]] + [""]
    if silences:
        L += ["## Silences", ""] + [f"- {a:.2f} → {b:.2f} s ({b - a:.2f} s)" for a, b in silences] + [""]
    if identiques:
        L += ["## Plans consécutifs quasi identiques", ""] + \
             [f"- plans {a} → {b} (écart image {x})" for a, b, x in identiques] + [""]
    if alertes or hors:
        L += ["## Alertes de l'EDL", ""] + [f"- plan {p['n']} ({p['clip']}) : {p['alerte']}" for p in alertes]
        L += [f"- plan {p['n']} ({p['clip']}) dépasse la fin du clip (dernière image tenue)" for p in hors]
        L += [""]
    L += ["## Clips à regénérer / problèmes", ""]
    L += [f"- **{c}** : {'; '.join(r)}" for c, r in regen] or ["- aucun"]
    longs = [p for p in plans if p["duree"] > cib["plan_max"] + 0.04]
    besoin = []
    if longs:
        besoin.append(f"{len(longs)} plan(s) > 4 s faute d'angle de rechange : générer un clip de RÉACTION "
                      f"muet (3-4 s, l'autre perso écoute) pour : " + ", ".join(sorted({p['clip'] for p in longs})))
    if len(plans) < cib["plans_min"]:
        besoin.append(f"{len(plans)} plans < {cib['plans_min']} : il manque des clips courts (inserts, réactions, "
                      f"plans larges) — viser 35-50 clips Grok de 3-6 s (tools/shotlist.py)")
    if duree < cib["duree"][0]:
        besoin.append(f"durée {duree:.0f} s < {cib['duree'][0]} s : ajouter des répliques/clips, ne pas rallonger les plans")
    if besoin:
        L += ["", "## À générer en plus", ""] + [f"- {b}" for b in besoin]
    open(os.path.join(ep, "out", "rapport.md"), "w").write("\n".join(L) + "\n")
    for a, b, c, v in res:
        print(f"{'✅' if v else '❌'} {a:36} {b:42} cible {c}")
    print(f"→ out/rapport.md, out/planche.jpg — {'LIVRABLE' if ok else 'NON LIVRABLE'}")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(fd.ep_dir(sys.argv[1])) else 1)
