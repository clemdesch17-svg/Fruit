#!/usr/bin/env python3
"""fd-edit — monte un épisode à partir de episodes/<EP>/shots.json.

Usage : python3 edit.py <serie> <EP>        ex. python3 edit.py le-pressoir S01E01
Chaque plan de shots.json : {"id", "clip", "debut", "fin", "repliques": [{"perso", "texte"}], ...}
`clip` = nom du fichier dans episodes/<EP>/rushes/ (ex. "P06.mp4"). Un même rush peut servir
plusieurs fois avec des fenêtres différentes. Champs optionnels : "raison" (pourquoi ce passage),
"role" (hook/relance/climax/cliff…), "punch" (punch-in 1.05-1.10), "texte_ecran".
Sortie : episodes/<EP>/final.mp4 + edit/montage.md + coupes.json.
"""
import json, os, sys

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RACINE, "pipeline"))
import montage, serie  # noqa: E402

DUREE_MIN, DUREE_MAX = 40.0, 75.0   # alerte (pas un refus) : la durée suit l'histoire


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    titre, ep = sys.argv[1], sys.argv[2]
    dossier = serie.dossier(titre)
    dep = os.path.join(dossier, "episodes", ep)
    shots = json.load(open(os.path.join(dep, "shots.json"), encoding="utf-8"))
    bib = serie.bible(titre)
    plans, clips = [], []
    for p in shots["plans"]:
        clip = os.path.join(dep, "rushes", p["clip"])
        if not os.path.exists(clip):
            clip = os.path.join(dossier, p["clip"])
        if not os.path.exists(clip):
            raise SystemExit(f"plan {p['id']} : clip absent {p['clip']}")
        if p.get("debut") is None or p.get("fin") is None:
            raise SystemExit(f"plan {p['id']} : `debut` et `fin` obligatoires (coupe serrée fd-edit)")
        d = float(p["fin"]) - float(p["debut"])
        if d > 4.0:
            raise SystemExit(f"plan {p['id']} : {d:.2f} s > 4 s (règle fd-edit : plans de 1 à 2,5 s, 3-4 s max pour un gros plan émotion)")
        for r in p.get("repliques", []):
            if r["perso"] not in bib["personnages"]:
                raise SystemExit(f"plan {p['id']} : perso inconnu {r['perso']}")
        plans.append(dict(p, n=p["id"]))
        clips.append(clip)
    prevu = sum(float(p["fin"]) - float(p["debut"]) for p in plans)
    if not DUREE_MIN <= prevu <= DUREE_MAX:
        print(f"ALERTE durée prévue {prevu:.1f} s hors 40-75 s — justifier dans shots.json (`justification_duree`), "
              "ne jamais rallonger avec du remplissage")
    partie = {"partie": int(shots.get("partie", 1)), "total": int(shots.get("total", 4)),
              "accroche": shots.get("accroche"), "accroche_duree": shots.get("accroche_duree", 2.8),
              "plans": plans}
    sortie = os.path.join(dep, "final.mp4")
    total, musique = montage.assembler(dossier, bib, partie, clips, sortie, couper=True)
    # coupes connues (pour fd-qa) : bornes des plans dans la vidéo finale
    t, coupes = 0.0, []
    for i in range(len(plans)):
        t += montage.duree(os.path.join(dep, "_montage", f"n{i:02d}.mp4"))
        coupes.append(round(t, 3))
    debuts = [0.0] + coupes[:-1]
    json.dump({"coupes_montage": coupes[:-1], "total": total,
               "plans": [{"id": p["id"], "role": p.get("role", ""), "debut": round(t0, 2)} for p, t0 in zip(plans, debuts)]},
              open(os.path.join(dep, "coupes.json"), "w"))
    os.makedirs(os.path.join(dep, "edit"), exist_ok=True)
    with open(os.path.join(dep, "edit", "montage.md"), "w", encoding="utf-8") as o:
        o.write(f"# Montage — {ep}\n\nDurée : {total:.2f} s · {len(plans)} plans\n\n"
                "| # | t | Rôle | Clip source | Entrée | Sortie | Durée | Raison du choix |\n|---|---|---|---|---|---|---|---|\n")
        for i, (p, t0) in enumerate(zip(plans, debuts)):
            fin_t = coupes[i]
            o.write(f"| {p['id']} | {t0:.1f} | {p.get('role', '')} | {p['clip']} | {float(p['debut']):.2f} | "
                    f"{float(p['fin']):.2f} | {fin_t - t0:.2f} | {p.get('raison', '')} |\n")
    print(f"→ {os.path.relpath(sortie)}  {total:.1f} s, {len(plans)} plans, musique : {'oui' if musique else 'non'}")


if __name__ == "__main__":
    main()
