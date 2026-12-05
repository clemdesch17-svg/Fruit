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
    y_fin, s_fin = luma(f, max(0, d - 0.1))
    mx, moy, silences = audio(f) if a_son else (0.0, -99.0, [(0, d)])
    longs = [s for s in silences if (s[1] or d - s[0]) > 1.0]

    tests = [
        ("Durée 30-45 s", 30 <= d <= 45, f"{d:.2f} s"),
        ("Format 1080×1920", (v["width"], v["height"]) == (1080, 1920), f"{v['width']}×{v['height']} @ {v['r_frame_rate']}"),
        ("Plan moyen ≤ 3 s", moyen <= 3.0, f"{moyen:.2f} s sur {len(plans)} plans"),
        ("Aucun plan > 4 s", maxi <= 4.0, f"max {maxi:.2f} s"),
        ("Ouverture en mouvement (0-1 s)", mv0 >= 1.5, f"diff. moyenne {mv0:.2f} (seuil 1,5)"),
        ("Fin ni noire ni grise", y_fin > 30 and s_fin > 12, f"luma {y_fin:.0f}, saturation {s_fin:.0f}"),
        ("Pas de silence > 1 s", not longs, ", ".join(f"{a}s ({l}s)" for a, l in longs) or "aucun"),
        ("Pas de saturation", mx < -0.1, f"crête {mx:.1f} dB, moyenne {moy:.1f} dB"),
    ]
    ok = all(t[1] for t in tests)

    pl = os.path.join(dep, "planches")
    os.makedirs(pl, exist_ok=True)
    txt = "drawtext=text='%{pts\\:hms}':fontcolor=yellow:fontsize=22:x=6:y=6:borderw=2"
    planche(f, os.path.join(pl, "toutes_2s.png"), f"fps=1/2,scale=216:384,{txt},tile=6x4")
    planche(f, os.path.join(pl, "hook_0-2s.png"), f"trim=0:2,fps=4,scale=270:480,{txt},tile=8x1")
    planche(f, os.path.join(pl, "fin_3s.png"), f"trim={max(0, d - 3):.2f}:{d:.2f},setpts=PTS-STARTPTS,fps=3,scale=270:480,{txt},tile=9x1")
    planche(f, os.path.join(pl, "sous-titres.png"), f"fps=1,crop=1080:900:0:900,scale=360:300,{txt},tile=6x7")

    with open(os.path.join(dep, "qa_report.md"), "w", encoding="utf-8") as o:
        o.write(f"# QA — {os.path.basename(dep)}\n\n**Verdict : {'✅ PASSE' if ok else '❌ ÉCHEC'}**\n\n")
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
                "- [ ] Frame 1 = action, pas de pose\n- [ ] Enjeu compris en < 2 s (texte + image)\n"
                "- [ ] 1 héros + 1 antagoniste clairement identifiés\n- [ ] Design du héros identique dans tous les plans\n"
                "- [ ] Sous-titres lisibles, 1-3 mots, pas dans la zone des boutons\n"
                "- [ ] Compréhensible seul, sans avoir vu d'autre épisode\n- [ ] Cliffhanger + coupe nette\n")
    for nom, r, m in tests:
        print(f"{'OK ' if r else 'KO '} {nom} — {m}")
    print(f"→ {os.path.join(dep, 'qa_report.md')}  ({'PASSE' if ok else 'ÉCHEC'})")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
