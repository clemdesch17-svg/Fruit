#!/usr/bin/env python3
"""fd-qa — contrôle bloquant d'un épisode monté.

Usage : python3 qa.py <dossier_episode>     (contient final.mp4, éventuellement coupes.json)
Écrit qa_report.md + planches/ (contact sheets) dans le dossier. Code retour 1 si un test bloquant échoue.
"""
import json, os, re, subprocess, sys

FF = ["ffmpeg", "-hide_banner", "-nostats"]


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(f):
    r = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
            "-of", "json", f])
    return json.loads(r.stdout)


def coupes_detectees(f, seuil=0.3):
    r = sh(FF + ["-i", f, "-vf", f"select='gt(scene,{seuil})',showinfo", "-an", "-f", "null", "-"])
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]


def mouvement(f, a, b):
    """Différence moyenne de luminance (0-255) entre frames sur [a, b] (0 = image figée)."""
    r = sh(FF + ["-ss", str(a), "-t", str(b - a), "-i", f, "-vf",
                 "scale=270:480,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
                 "-an", "-f", "null", "-"])
    v = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r.stderr)]
    return sum(v) / len(v) if v else 0.0


def serie_mouvement(f, fps=15):
    """[(t, diff)] : différence de luminance entre images successives, sur toute la vidéo."""
    r = sh(FF + ["-i", f, "-vf", f"fps={fps},scale=270:480,format=gray,tblend=all_mode=difference,"
                 "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-an", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    vs = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r.stderr)]
    return list(zip(ts, vs))


def dialogues(ass):
    """Intervalles [(début, fin)] des sous-titres (= répliques) du montage."""
    if not os.path.exists(ass):
        return []
    def sec(h):
        a, b, c = h.split(":")
        return int(a) * 3600 + int(b) * 60 + float(c)
    out = []
    for l in open(ass, encoding="utf-8"):
        if l.startswith("Dialogue:"):
            c = l.split(",", 3)
            out.append((sec(c[1]), sec(c[2])))
    return out


def temps_morts(mvt, coupes, dial, d, seuil=0.6, mini=1.5):
    """Passages > `mini` s sans mouvement (diff < seuil), sans réplique et sans changement de plan."""
    vivant = []
    for t, v in mvt:
        actif = v >= seuil or any(a - 0.2 <= t <= b + 0.2 for a, b in dial) or any(abs(t - c) < 0.25 for c in coupes)
        vivant.append((t, actif))
    morts, debut = [], None
    for t, actif in vivant + [(d, True)]:
        if not actif and debut is None:
            debut = t
        elif actif and debut is not None:
            if t - debut > mini:
                morts.append((round(debut, 1), round(t - debut, 1)))
            debut = None
    return morts


def luma(f, t):
    r = sh(FF + ["-ss", str(t), "-i", f, "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG,"
                 "metadata=print:key=lavfi.signalstats.SATAVG", "-f", "null", "-"])
    y = re.findall(r"YAVG=([\d.]+)", r.stderr)
    s = re.findall(r"SATAVG=([\d.]+)", r.stderr)
    return (float(y[0]) if y else 0.0), (float(s[0]) if s else 0.0)


def audio(f):
    r = sh(FF + ["-i", f, "-af", "volumedetect,silencedetect=n=-40dB:d=1", "-vn", "-f", "null", "-"])
    mx = re.findall(r"max_volume: ([-\d.]+) dB", r.stderr)
    moy = re.findall(r"mean_volume: ([-\d.]+) dB", r.stderr)
    deb = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", r.stderr)]
    fin = re.findall(r"silence_end: ([-\d.]+) \| silence_duration: ([\d.]+)", r.stderr)
    silences = [(round(float(e) - float(d), 2), round(float(d), 2)) for e, d in fin]
    if len(deb) > len(fin):   # silence qui va jusqu'au bout
        silences.append((round(deb[-1], 2), None))
    return (float(mx[0]) if mx else 0.0), (float(moy[0]) if moy else -99.0), silences


def planche(f, sortie, filtre):
    sh(FF + ["-y", "-loglevel", "error", "-i", f, "-vf", filtre, "-frames:v", "1", sortie])


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    dep = os.path.abspath(sys.argv[1])
    f = os.path.join(dep, "final.mp4")
    info = probe(f)
    d = float(info["format"]["duration"])
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a_son = any(s["codec_type"] == "audio" for s in info["streams"])
    connues = []
    cj = os.path.join(dep, "coupes.json")
    if os.path.exists(cj):
        connues = json.load(open(cj)).get("coupes_montage", [])
    det = coupes_detectees(f)
    coupes = sorted(set(round(c, 1) for c in connues + det))
    coupes = [c for i, c in enumerate(coupes) if 0.3 < c < d - 0.3 and (i == 0 or c - coupes[i - 1] > 0.4)]
    bornes = [0.0] + coupes + [d]
    plans = [round(b - a, 2) for a, b in zip(bornes, bornes[1:])]
    moyen, maxi = d / len(plans), max(plans)
    mv0 = mouvement(f, 0, 1.0)
    fins = [luma(f, max(0, d - x)) for x in (1.9, 1.3, 0.7, 0.1)]
    y_fin = min(y for y, _ in fins); s_fin = min(s_ for _, s_ in fins)
    mx, moy, silences = audio(f) if a_son else (0.0, -99.0, [(0, d)])
    longs = [s for s in silences if (s[1] or d - s[0]) > 1.0]
    mvt = serie_mouvement(f)
    dial = dialogues(os.path.join(dep, "_montage", "sous-titres.ass"))
    morts = temps_morts(mvt, coupes, dial, d)
    # relance vers 25-35 s : un plan marqué « relance » (coupes.json) ou un pic de mouvement net
    roles = json.load(open(cj)).get("plans", []) if os.path.exists(cj) else []
    relance_plan = [p for p in roles if p.get("role") == "relance" and 22 <= p["debut"] <= 38]
    vs = sorted(v for _, v in mvt) or [0]
    mediane = vs[len(vs) // 2]
    pic = max([v for t, v in mvt if 25 <= t <= 35] or [0])
    relance_ok = d < 40 or bool(relance_plan) or pic >= 2.5 * max(mediane, 0.5)
    sj = os.path.join(dep, "shots.json")
    justif = json.load(open(sj, encoding="utf-8")).get("justification_duree", "") if os.path.exists(sj) else ""

    tests = [
        ("Format 1080×1920", (v["width"], v["height"]) == (1080, 1920), f"{v['width']}×{v['height']} @ {v['r_frame_rate']}"),
        ("Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe)", not morts,
         ", ".join(f"{a} s ({l} s)" for a, l in morts) or "aucun"),
        ("Relance entre 25 et 35 s", relance_ok,
         (f"plan {relance_plan[0]['id']} à {relance_plan[0]['debut']} s" if relance_plan else f"pic mouvement {pic:.1f} / médiane {mediane:.1f}")),
        ("Plan moyen ≤ 3 s", moyen <= 3.0, f"{moyen:.2f} s sur {len(plans)} plans"),
        ("Aucun plan > 4 s", maxi <= 4.0, f"max {maxi:.2f} s"),
        ("Ouverture en mouvement (0-1 s)", mv0 >= 1.5, f"diff. moyenne {mv0:.2f} (seuil 1,5)"),
        ("2 dernières s ni noires ni grises", y_fin > 30 and s_fin > 12, f"luma min {y_fin:.0f}, saturation min {s_fin:.0f}"),
        ("Pas de silence > 1 s", not longs, ", ".join(f"{a}s ({l}s)" for a, l in longs) or "aucun"),
        ("Pas de saturation", mx < -0.1, f"crête {mx:.1f} dB, moyenne {moy:.1f} dB"),
    ]
    alerte_duree = not 55 <= d <= 95
    ok = all(t[1] for t in tests)

    pl = os.path.join(dep, "planches")
    os.makedirs(pl, exist_ok=True)
    txt = "drawtext=text='%{pts\\:hms}':fontcolor=yellow:fontsize=22:x=6:y=6:borderw=2"
    planche(f, os.path.join(pl, "toutes_2s.png"), f"fps=1/2,scale=216:384,{txt},tile=8x5")
    planche(f, os.path.join(pl, "hook_0-2s.png"), f"trim=0:2,fps=4,scale=270:480,{txt},tile=8x1")
    planche(f, os.path.join(pl, "fin_3s.png"), f"trim={max(0, d - 3):.2f}:{d:.2f},setpts=PTS-STARTPTS,fps=3,scale=270:480,{txt},tile=9x1")
    planche(f, os.path.join(pl, "sous-titres.png"), f"fps=1,crop=1080:900:0:900,scale=360:300,{txt},tile=8x10")

    with open(os.path.join(dep, "qa_report.md"), "w", encoding="utf-8") as o:
        o.write(f"# QA — {os.path.basename(dep)}\n\n**Verdict : {'✅ PASSE' if ok else '❌ ÉCHEC'}**\n\n")
        o.write(f"**Durée : {d:.2f} s** (cible 1:00-1:30)" + (f" — ⚠️ ALERTE hors 55-95 s. Justification : {justif or 'À FOURNIR'}" if alerte_duree else " ✅") + "\n\n")
        o.write("| Test bloquant | Résultat | Mesure |\n|---|---|---|\n")
        for nom, r, m in tests:
            o.write(f"| {nom} | {'✅' if r else '❌'} | {m} |\n")
        o.write(f"\n## Plans ({len(plans)})\n\nCoupes (s) : {', '.join(f'{c:.1f}' for c in coupes)}\n\n"
                f"Durées : {', '.join(f'{p:.1f}' for p in plans)}\n\n")
        o.write("## Planches contact\n\n- `planches/hook_0-2s.png` — 0-2 s à 4 i/s (mouvement dès la 1re image, enjeu lisible)\n"
                "- `planches/toutes_2s.png` — 1 image / 2 s (cohérence du héros, variété des cadrages)\n"
                "- `planches/sous-titres.png` — bas d'écran 1 i/s (lisibilité, zone sûre)\n"
                "- `planches/fin_3s.png` — 3 dernières secondes (coupe nette, pas d'écran de fin)\n\n"
                "## Checklist humaine (à cocher après avoir REGARDÉ les planches)\n\n"
                "- [ ] On comprend qui est le héros en moins de 3 s\n- [ ] On comprend l'enjeu en moins de 2 s\n"
                "- [ ] 2 personnages principaux maximum à l'écran à la fois\n"
                "- [ ] Le héros est identique dans tous les plans (marqueurs visuels présents)\n"
                "- [ ] Aucun défaut IA visible (mains, visages qui changent, texte illisible dans le décor)\n"
                "- [ ] Sous-titres lisibles et dans la zone sûre\n- [ ] L'épisode se comprend sans les précédents\n"
                "- [ ] Aucun texte « abonne-toi / like » qui prend l'écran à la fin\n"
                "- [ ] Le cliffhanger donne vraiment envie de voir la suite\n")
    print(f"{'ALERTE' if alerte_duree else 'OK '} Durée {d:.2f} s (cible 60-90 s)")
    for nom, r, m in tests:
        print(f"{'OK ' if r else 'KO '} {nom} — {m}")
    print(f"→ {os.path.join(dep, 'qa_report.md')}  ({'PASSE' if ok else 'ÉCHEC'})")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
