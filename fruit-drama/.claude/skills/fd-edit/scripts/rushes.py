#!/usr/bin/env python3
"""fd-edit — inventaire des rushes d'un épisode.

Usage : python3 rushes.py <serie> <EP>
Lit episodes/<EP>/rushes/*.mp4 : durée, résolution, fps, audio (ffprobe), mots prononcés (whisper),
planche 4 i/s par clip (edit/planches_rushes/<clip>.png, à REGARDER), plans de shots.json sans rush.
Sortie : edit/rushes.md.
"""
import glob, json, os, subprocess, sys

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RACINE, "pipeline"))
import serie, transcrire  # noqa: E402


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", f],
                       capture_output=True, text=True)
    j = json.loads(r.stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    n, d = v["r_frame_rate"].split("/")
    return (float(j["format"]["duration"]), f"{v['width']}×{v['height']}", round(int(n) / int(d), 2),
            any(s["codec_type"] == "audio" for s in j["streams"]))


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    dep = os.path.join(serie.dossier(sys.argv[1]), "episodes", sys.argv[2])
    clips = sorted(glob.glob(os.path.join(dep, "rushes", "*.mp4")))
    if not clips:
        raise SystemExit(f"Aucun rush dans {os.path.join(dep, 'rushes')} — dépose les clips (P01.mp4, P02b.mp4…).")
    pl = os.path.join(dep, "edit", "planches_rushes")
    os.makedirs(pl, exist_ok=True)
    mots = transcrire.mots_des_clips(clips, os.path.join(dep, "rushes", "mots.json"))
    lignes = ["# Inventaire des rushes\n", "| Clip | Durée | Résolution | fps | Audio | Paroles (whisper) |", "|---|---|---|---|---|---|"]
    for c in clips:
        nom = os.path.basename(c)
        d, res, fps, son = probe(c)
        txt = " ".join(f"{w}@{a:.1f}" for w, a, _ in mots.get(nom, []))
        if "Sous" in txt and "titr" in txt:
            txt = "(muet — hallucination whisper ignorée)"
        lignes.append(f"| {nom} | {d:.2f} s | {res} | {fps} | {'oui' if son else 'NON'} | {txt or '—'} |")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c, "-vf",
                        "fps=4,scale=135:240,drawtext=text='%{pts\\:hms}':fontcolor=yellow:fontsize=12:x=3:y=3,tile=10x4",
                        "-frames:v", "1", os.path.join(pl, nom.replace(".mp4", ".png"))], check=True)
    sj = os.path.join(dep, "shots.json")
    if os.path.exists(sj):
        plans = json.load(open(sj, encoding="utf-8"))["plans"]
        presents = {os.path.basename(c) for c in clips}
        manquants = sorted({p["clip"] for p in plans if p.get("clip") and os.path.basename(p["clip"]) not in presents})
        lignes += ["", "## Plans de shots.json sans rush", ""] + ([f"- {m}" for m in manquants] or ["- aucun"])
    lignes += ["", f"Planches 4 i/s : `edit/planches_rushes/` ({len(clips)} clips) — à regarder avant de choisir les fenêtres."]
    open(os.path.join(dep, "edit", "rushes.md"), "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print("\n".join(lignes))


if __name__ == "__main__":
    main()
