#!/usr/bin/env python3
"""Fabrique une histoire factice (series/_test-montage/P1) : 5 clips de couleur numérotés
et des « voix » en bips (un bip par mot, durées différentes), pour tester le montage.

    python3 montage/tests/fabrique_test.py && python3 montage/monte_episode.py _test-montage P1
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import POLICES, SERIES, run  # noqa: E402

RACINE = SERIES / "_test-montage"
P = RACINE / "P1"

# id, couleur, mouvement ?
CLIPS = [("P1-01", "0xC0392B", True), ("P1-02", "0x2E86C1", False), ("P1-03", "0x27AE60", True),
         ("P1-04", "0x8E44AD", False), ("P1-05", "0xE67E22", True)]

VOIX = {  # fichier -> (texte, durées des bips en s)
    "P1-V01": ("Le CLASICO des jeunes !", [0.18, 0.55, 0.22, 0.40]),
    "P1-V02": ("Ce soir, c'est mon MATCH.", [0.20, 0.30, 0.25, 0.22, 0.50]),
    "P1-V03": ("Golden chambre le banc du POTAGER !", [0.35, 0.40, 0.15, 0.30, 0.15, 0.60]),
    "P1-V04": ("T'as aucun TALENT…", [0.20, 0.35, 0.55]),
    "P1-V05": ("Toi… tu vas PAYER.", [0.40, 0.15, 0.20, 0.55]),
}


def clip(cid, couleur, bouge):
    sortie = P / "clips" / f"{cid}.mp4"
    police = POLICES / "Anton-Regular.ttf"
    num = cid.split("-")[1]
    filtre = (f"[0:v]drawtext=fontfile={police}:text='{num}':fontsize=520:fontcolor=white@0.9:"
              f"x=(w-text_w)/2:y=(h-text_h)/2-80,"
              f"drawtext=fontfile={police}:text='{cid}':fontsize=70:fontcolor=white:x=(w-text_w)/2:y=1050[f]")
    if bouge:
        filtre += (";[1:v]format=rgba[b];[f][b]overlay=x='mod(t*420\\,704)-60':"
                   "y='900+120*sin(t*3)'[v]")
        entrees = ["-f", "lavfi", "-i", f"color=c={couleur}:s=704x1280:r=24:d=8.04",
                   "-f", "lavfi", "-i", "color=c=white:s=120x120:r=24:d=8.04"]
    else:
        filtre += ";[f]null[v]"
        entrees = ["-f", "lavfi", "-i", f"color=c={couleur}:s=704x1280:r=24:d=8.04"]
    run(["ffmpeg", "-v", "error", "-y", *entrees, "-filter_complex", filtre, "-map", "[v]",
         "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-t", "8.04", str(sortie)])


def voix(nom, durees):
    sr = 44100
    morceaux = [np.zeros(int(0.12 * sr))]
    for k, d in enumerate(durees):
        t = np.arange(int(d * sr)) / sr
        env = np.minimum(1, np.minimum(t / 0.01, (d - t) / 0.02))
        morceaux.append(0.5 * env * np.sin(2 * np.pi * (520 + 90 * k) * t))
        morceaux.append(np.zeros(int(0.09 * sr)))
    sig = np.concatenate(morceaux).astype(np.float32)
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
         "-c:a", "libmp3lame", "-b:a", "128k", str(P / "voix" / f"{nom}.mp3")], entree=sig.tobytes())


def main():
    for d in ("clips", "voix"):
        (P / d).mkdir(parents=True, exist_ok=True)
    for c in CLIPS:
        clip(*c)
    for nom, (_, durees) in VOIX.items():
        voix(nom, durees)

    def v(nom, loc, **k):
        return {"fichier": f"voix/{nom}.mp3", "locuteur": loc, "texte": VOIX[nom][0], **k}

    dec = {
        "histoire": "_test-montage", "partie": 1, "titre_carte": "PARTIE 1",
        "fin": {"noir": 0.6, "carte": 1.2, "sfx": "boom"},
        "musique": [{"de": 0.0, "a": None, "piste": "tension"}],
        "plans": [
            {"id": "P1-01", "clip": "clips/P1-01.mp4", "duree": 2.5, "type": "ensemble",
             "camera": "auto", "transition_entree": "coupe",
             "voix": [v("P1-V01", "commentateur")],
             "sfx": [{"categorie": "crowd", "debut_dans_plan": 0.0, "gain_db": -10}],
             "overlay": {"modele": "horloge", "texte": "90'"}},
            {"id": "P1-02", "clip": "clips/P1-02.mp4", "duree": 2.0, "type": "gros_plan_extreme",
             "transition_entree": "eclair", "voix": [v("P1-V02", "golden")]},
            {"id": "P1-03", "clip": "clips/P1-03.mp4", "duree": 2.6, "type": "insert",
             "transition_entree": "coupe", "vitesse": 0.5,
             "voix": [v("P1-V03", "commentateur")],
             "overlay": {"modele": "notification", "texte": "Golden a publié une vidéo"}},
            {"id": "P1-04", "clip": "clips/P1-04.mp4", "duree": 2.4, "type": "face_a_face",
             "transition_entree": "eclair", "flashback": True,
             "zoom_punch": {"echelle": 1.6, "centre": [0.5, 0.35]},
             "voix": [v("P1-V04", "celeri", echo=True)]},
            {"id": "P1-05", "clip": "clips/P1-05.mp4", "duree": 3.0, "type": "contre_plongee",
             "transition_entree": "flash_blanc", "silence_avant": 0.5,
             "voix": [v("P1-V05", "golden")],
             "overlay": {"modele": "score", "texte": "2 - 2"}},
        ],
    }
    (P / "decoupage.json").write_text(json.dumps(dec, ensure_ascii=False, indent=2), encoding="utf-8")
    (RACINE / "bible.json").write_text(json.dumps({
        "titre": "Test montage", "police": "Anton", "taille_sous_titres": 134,
        "couleur_mot_vert": "#39FF14",
        "personnages": {"commentateur": {"nom": "Commentateur"}, "golden": {"nom": "Golden"},
                        "celeri": {"nom": "Céleri"}}}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK : {P}")


if __name__ == "__main__":
    main()
