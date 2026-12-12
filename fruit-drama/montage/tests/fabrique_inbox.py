#!/usr/bin/env python3
"""Faux inbox pour tester /range puis /monte avec des voix 100 % Grok.

Vrais clips Grok de la P2 (rushes), aux noms aléatoires, déposés dans le désordre :
- 4 clips dont la réplique est dite À L'ÉCRAN (dont 2 versions du même plan) ;
- 1 « clip voix » pour une réplique HORS CHAMP (nommé n'importe comment) ;
- 3 clips sans réplique du découpage (dont un où Pato dit une autre phrase) ;
- 1 zip (découpage + 2 clips).
Plusieurs plans réutilisent le clip d'un autre plan (règle « un clip, plusieurs plans »).

    python3 montage/tests/fabrique_inbox.py && python3 montage/range_episode.py _test-grok P2 \
        && python3 montage/monte_episode.py _test-grok P2
"""
import json
import os
import shutil
import sys
import time
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import RACINE, SERIES  # noqa: E402

RUSH = SERIES / "joue-comme-une-patate" / "episodes" / "S01E02" / "rushes"
INBOX = RACINE / "inbox"
T0 = time.time() - 3600

# (rush, nom aléatoire, dans le zip ?) dans l'ordre de dépôt (= ordre des dates)
CLIPS = [("C11", "grok_video_8f3a.mp4", False),            # Céleri « T'es prêt » (à l'écran)
         ("C02", "grok-video-2b91e7.mp4", False),          # pneu dans les escaliers (muet)
         ("C13", "video (7).mp4", True),                    # Céleri « la finale » → clip voix hors champ
         ("C09_v1_rejete", "download_77e1.mp4", False),    # Pato « vieux con », version 1
         ("C10_muet", "grok_video_c04d.mp4", False),       # contrôle de la poitrine (muet)
         ("C07", "IMG_4471.mp4", False),                    # Céleri « le talent » (à l'écran)
         ("C09", "grok_video_91aa.mp4", True),              # Pato « vieux con », version 2
         ("C16", "grok_video_e5f0.mp4", False),             # Pato dit une autre phrase (pas au découpage)
         ("C12", "video (9).mp4", False)]                    # Pato « six mois » (à l'écran)


def plan(id_, type_, duree, clip=None, voix=None, **kw):
    p = {"id": id_, "clip": clip or f"clips/{id_}.mp4", "duree": duree, "type": type_,
         "personnages": kw.pop("personnages", []), "description": kw.pop("description", ""),
         "voix": voix or []}
    p.update(kw)
    return p


def voix(id_, locuteur, texte, **kw):
    return {"fichier": f"voix/{id_}.wav", "locuteur": locuteur, "texte": texte, **kw}


DEC = {
    "histoire": "_test-grok", "partie": 2, "titre_carte": "PARTIE 2",
    "musique": [{"de": 0.0, "a": None, "piste": "tension"}],
    "plans": [
        plan("P2-01", "insert", 2.0, personnages=["pato"], description="le pneu dans les escaliers"),
        plan("P2-02", "gros_plan", 1.6, personnages=["celeri"], description="Céleri : le talent",
             voix=[voix("P2-V01", "celeri", "Le TALENT gagne des matchs, gamin. Le travail, lui, il gagne des carrières.")]),
        plan("P2-03", "plan_moyen", 2.4, clip="clips/P2-01.mp4", in_=2.4, personnages=["pato"],
             description="même clip que P2-01, plus loin", zoom_punch={"echelle": 1.5, "centre": [0.5, 0.45]}),
        plan("P2-04", "contre_plongee", 2.2, personnages=["pato"], description="contrôle de la poitrine"),
        plan("P2-05", "face_a_face", 1.8, personnages=["pato", "maman"], description="Pato refuse de s'arrêter",
             voix=[voix("P2-V02", "pato", "Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant.")]),
        plan("P2-06", "insert", 2.0, clip="clips/P2-04.mp4", in_=3.4, personnages=["pato"],
             description="même clip que P2-04 : le ballon sous le pied"),
        plan("P2-07", "ensemble", 2.4, personnages=["pato"], description="Pato, autre phrase (son = ambiance)"),
        plan("P2-08", "gros_plan", 1.6, personnages=["celeri"], description="Céleri : t'es prêt",
             voix=[voix("P2-V03", "celeri", "T'es PRÊT, gamin. Six mois que j'attendais de voir ça.")]),
        plan("P2-09", "plongee_pov", 2.6, clip="clips/P2-04.mp4", in_=0.5, personnages=["pato"],
             description="même clip que P2-04, début"),
        plan("P2-10", "insert", 3.0, clip="clips/P2-01.mp4", in_=4.0, personnages=["pato"], silence_avant=0.4,
             description="hors champ : Céleri annonce la finale",
             voix=[voix("P2-V04", "celeri", "Leur attaquant s'est cassé la jambe. Le club du quartier te veut "
                                            "pour la FINALE. Samedi, quinze heures.", hors_champ=True)]),
        plan("P2-11", "plan_moyen", 3.0, clip="clips/P2-07.mp4", in_=2.0, personnages=["pato"],
             description="même clip que P2-07"),
        plan("P2-12", "gros_plan_extreme", 1.6, personnages=["pato"], description="Pato : six mois",
             voix=[voix("P2-V05", "pato", "Six mois. Plus personne va rire de MOI. Plus jamais.")]),
        plan("P2-13", "contre_plongee", 2.4, clip="clips/P2-04.mp4", in_=2.0, personnages=["pato"],
             description="même clip que P2-04 (fin de la réplique hors champ)"),
    ],
}
for p in DEC["plans"]:           # « in » est un mot-clé Python
    if "in_" in p:
        p["in"] = p.pop("in_")


def main():
    shutil.rmtree(INBOX, ignore_errors=True)
    shutil.rmtree(SERIES / "_test-grok", ignore_errors=True)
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
    (tmp / "P2_decoupage_final.json").write_text(json.dumps(DEC, ensure_ascii=False, indent=2), encoding="utf-8")
    zf.write(tmp / "P2_decoupage_final.json", "P2_decoupage_final.json")
    zf.close()
    shutil.rmtree(tmp)
    for f in sorted(INBOX.iterdir()):
        print(f.name)


if __name__ == "__main__":
    main()
