#!/usr/bin/env python3
"""Faux inbox pour tester /range : 5 vrais clips Grok (rushes de P2) aux noms aléatoires,
dont 2 versions du même plan, 3 vraies voix, et 1 zip (découpage + CSV + 2 clips + 1 voix).
Le découpage annonce 4 plans et 4 voix : il doit manquer une voix.

    python3 montage/tests/fabrique_inbox.py && python3 montage/range_episode.py _test-range P3
"""
import json
import os
import shutil
import sys
import time
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import RACINE, SERIES, run  # noqa: E402

RUSH = SERIES / "joue-comme-une-patate" / "episodes" / "S01E02" / "rushes"
INBOX = RACINE / "inbox"
T0 = time.time() - 3600

# (rush, nom aléatoire, dans le zip ?) dans l'ordre de génération
CLIPS = [("C07", "grok_video_8f3a.mp4", False),
         ("C09_v1_rejete", "grok-video-2b91e7.mp4", False),   # plan 2, version 1
         ("C09", "grok_video_c04d.mp4", False),                # plan 2, version 2 (même image de départ)
         ("C11", "video (3).mp4", True),
         ("C12", "download_77e1.mp4", True)]
VOIX = [("C12", "ElevenLabs_2026-12-12T10_31_05_Pato.mp3", False),
        ("C07", "ElevenLabs_2026-12-12T10_29_44_Celeri.mp3", False),
        ("C11", "audio_c11.wav", True)]

DEC = {
    "histoire": "_test-range", "partie": 3, "titre_carte": "PARTIE 3",
    "plans": [
        {"id": "P3-01", "clip": "clips/P3-01.mp4", "duree": 2.5, "type": "gros_plan",
         "personnages": ["celeri"], "description": "Céleri, leçon sur le talent",
         "voix": [{"fichier": "voix/P3-V01.mp3", "locuteur": "celeri",
                   "texte": "Le TALENT gagne des matchs, gamin. Le travail, lui, il gagne des carrières."}]},
        {"id": "P3-02", "clip": "clips/P3-02.mp4", "duree": 2.5, "type": "face_a_face",
         "personnages": ["pato", "maman"], "description": "Pato refuse de s'arrêter",
         "voix": [{"fichier": "voix/P3-V02.mp3", "locuteur": "pato",
                   "texte": "Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant."}]},
        {"id": "P3-03", "clip": "clips/P3-03.mp4", "duree": 2.5, "type": "plan_moyen",
         "personnages": ["celeri"], "description": "Céleri : t'es prêt",
         "voix": [{"fichier": "voix/P3-V03.mp3", "locuteur": "celeri",
                   "texte": "T'es PRÊT, gamin. Six mois que j'attendais de voir ça."}]},
        {"id": "P3-04", "clip": "clips/P3-04.mp4", "duree": 3.0, "type": "gros_plan_extreme",
         "personnages": ["pato"], "description": "Pato, déterminé",
         "voix": [{"fichier": "voix/P3-V04.mp3", "locuteur": "pato",
                   "texte": "Six mois. Plus personne va rire de MOI. Plus jamais."}]},
    ],
}
CSV = ("fichier;personnage;texte_elevenlabs_a_coller;texte_sous_titres\n"
       "P3-V01.mp3;celeri;[calm] Le talent gagne des matchs, gamin. Le travail, lui, il gagne des carrières.;"
       "Le TALENT gagne des matchs, gamin. Le travail, lui, il gagne des carrières.\n"
       "P3-V02.mp3;pato;[angry] Je m'arrêterai quand ce vieux con dira mon nom avec respect. Pas avant.;"
       "Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant.\n"
       "P3-V03.mp3;celeri;[proud] T'es prêt, gamin. Six mois que j'attendais de voir ça.;"
       "T'es PRÊT, gamin. Six mois que j'attendais de voir ça.\n"
       "P3-V04.mp3;pato;[determined] Six mois. Plus personne va rire de moi. Plus jamais.;"
       "Six mois. Plus personne va rire de MOI. Plus jamais.\n")


def main():
    shutil.rmtree(INBOX, ignore_errors=True)
    shutil.rmtree(SERIES / "_test-range", ignore_errors=True)
    INBOX.mkdir()
    tmp = INBOX / "_prep"
    tmp.mkdir()
    zf = zipfile.ZipFile(INBOX / "grok_export_lot2.zip", "w")
    t = T0
    for rush, nom, dans_zip in CLIPS:
        t += 90
        dest = (tmp if dans_zip else INBOX) / nom
        shutil.copy(RUSH / f"{rush}.mp4", dest)
        os.utime(dest, (t, t))
        if dans_zip:
            zf.write(dest, nom)                        # la date du fichier part dans le zip
    for rush, nom, dans_zip in VOIX:
        t += 30
        dest = (tmp if dans_zip else INBOX) / nom
        run(["ffmpeg", "-v", "error", "-y", "-i", str(RUSH / f"{rush}.mp4"), "-vn", "-t", "6.2", str(dest)])
        os.utime(dest, (t, t))
        if dans_zip:
            zf.write(dest, f"voix/{nom}")
    (tmp / "P3_decoupage_final.json").write_text(json.dumps(DEC, ensure_ascii=False, indent=2), encoding="utf-8")
    (tmp / "P3_voix_a_generer.csv").write_text(CSV, encoding="utf-8")
    zf.write(tmp / "P3_decoupage_final.json", "P3_decoupage_final.json")
    zf.write(tmp / "P3_voix_a_generer.csv", "P3_voix_a_generer.csv")
    zf.close()
    shutil.rmtree(tmp)
    for f in sorted(INBOX.iterdir()):
        print(f.name)


if __name__ == "__main__":
    main()
