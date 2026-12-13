#!/usr/bin/env python3
"""Faux inbox pour tester /range puis /monte : clips générés dans l'ordre des prompts.

Vrais clips Grok de la P2 (rushes), aux noms aléatoires, datés dans l'ordre de génération
(= ordre de prompts.md : chaque plan, puis le clip voix de sa réplique hors champ) :
- 1 plan = 1 clip ; un plan a 2 versions (générées l'une après l'autre) ;
- 1 « clip voix » pour une réplique HORS CHAMP ;
- 1 clip où Pato dit une phrase qui n'est pas au découpage (son = ambiance) ;
- 1 zip (découpage + 2 clips).

    python3 montage/tests/fabrique_inbox.py && python3 montage/range_episode.py _test-grok P2 \
        && python3 montage/monte_episode.py _test-grok P2
    python3 montage/tests/fabrique_inbox.py --desordre   # 2 clips inversés → alerte « ordre décalé ? »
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

# (rush, nom aléatoire, dans le zip ?) dans l'ordre de génération (= ordre des dates)
CLIPS = [("C02", "grok-video-2b91e7.mp4", False),          # P2-01 pneu dans les escaliers (muet)
         ("C07", "IMG_4471.mp4", False),                    # P2-02 Céleri « le talent » (à l'écran)
         ("C10_muet", "grok_video_c04d.mp4", False),       # P2-03 contrôle de la poitrine (muet)
         ("C09_v1_rejete", "download_77e1.mp4", False),    # P2-04 Pato « vieux con », version 1
         ("C09", "grok_video_91aa.mp4", True),              # P2-04 version 2
         ("C16", "grok_video_e5f0.mp4", False),             # P2-05 Pato dit une autre phrase
         ("C11", "grok_video_8f3a.mp4", False),             # P2-06 Céleri « T'es prêt » (à l'écran)
         ("C10_v1_rejete", "grok_video_0b2c.mp4", False),  # P2-07 plan de la réplique hors champ
         ("C13", "video (7).mp4", True),                    # clip voix P2-V04 (son seul)
         ("C12", "video (9).mp4", False)]                    # P2-08 Pato « six mois » (à l'écran)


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
        plan("P2-03", "contre_plongee", 3.2, personnages=["pato"], description="contrôle de la poitrine"),
        plan("P2-04", "face_a_face", 1.8, personnages=["pato", "maman"], description="Pato refuse de s'arrêter",
             voix=[voix("P2-V02", "pato", "Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant.")]),
        plan("P2-05", "ensemble", 3.2, personnages=["pato"], description="Pato, autre phrase (son = ambiance)"),
        plan("P2-06", "gros_plan", 1.6, personnages=["celeri"], description="Céleri : t'es prêt",
             voix=[voix("P2-V03", "celeri", "T'es PRÊT, gamin. Six mois que j'attendais de voir ça.")]),
        plan("P2-07", "plan_moyen", 3.4, personnages=["pato"], silence_avant=0.4,
             description="hors champ : Céleri annonce la finale",
             voix=[voix("P2-V04", "celeri", "Leur attaquant s'est cassé la jambe. Le club du quartier te veut "
                                            "pour la FINALE. Samedi, quinze heures.", hors_champ=True)]),
        plan("P2-08", "gros_plan_extreme", 3.0, personnages=["pato"], description="Pato : six mois",
             voix=[voix("P2-V05", "pato", "Six mois. Plus personne va rire de MOI. Plus jamais.")]),
    ],
}
DECORS = {"P2-01": "escaliers", "P2-02": "vestiaire", "P2-03": "vestiaire", "P2-04": "salon",
          "P2-05": "salon", "P2-06": "terrain", "P2-07": "terrain", "P2-08": "terrain"}
for p in DEC["plans"]:           # lieu de chaque plan : éclair à chaque changement
    p["decor"] = DECORS[p["id"]]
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
    clips = list(CLIPS)
    if "--desordre" in sys.argv:               # erreur d'ordre : P2-05 et P2-06 générés à l'envers
        clips[5], clips[6] = clips[6], clips[5]
    for rush, nom, dans_zip in clips:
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
