"""Montage P3 FINALE « Le coco qu'elle a jeté » : comme fd-edit/edit.py, sans le plafond de 4 s
(chaque plan porte une réplique complète de ~5 s, règle de la série)."""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RACINE, "pipeline"))
import montage, serie
titre = "le-mari-cache"
dossier = serie.dossier(titre); bib = serie.bible(titre)
shots = json.load(open(os.path.join(ICI, "shots.json"), encoding="utf-8"))
plans = [dict(p, n=p["id"]) for p in shots["plans"]]
clips = [os.path.join(ICI, "rushes", p["clip"]) for p in plans]
partie = {k: shots[k] for k in ("partie", "total", "accroche", "accroche_duree", "debruiter", "fin_texte")}; partie["plans"] = plans
sortie = os.path.join(ICI, "final.mp4")
total, musique = montage.assembler(dossier, bib, partie, clips, sortie, couper=True)
t, coupes = 0.0, []
for i in range(len(plans)):
    t += montage.duree(os.path.join(ICI, "_montage", f"n{i:02d}.mp4")); coupes.append(round(t, 3))
debuts = [0.0] + coupes[:-1]
json.dump({"coupes_montage": coupes[:-1], "total": total,
           "plans": [{"id": p["id"], "role": p["role"], "debut": round(t0, 2)} for p, t0 in zip(plans, debuts)]},
          open(os.path.join(ICI, "coupes.json"), "w"))
os.makedirs(os.path.join(ICI, "edit"), exist_ok=True)
with open(os.path.join(ICI, "edit", "montage.md"), "w", encoding="utf-8") as o:
    o.write(f"# Montage — P3 FINALE\n\nDurée : {total:.2f} s · {len(plans)} plans\n\n| # | t | Rôle | Clip | Entrée | Sortie | Durée | Raison |\n|---|---|---|---|---|---|---|---|\n")
    for i, (p, t0) in enumerate(zip(plans, debuts)):
        o.write(f"| {p['id']} | {t0:.1f} | {p['role']} | {p['clip']} | {p.get('debut',0):.2f} | {p.get('fin',0):.2f} | {coupes[i]-t0:.2f} | {p['raison']} |\n")
print(f"final.mp4 {total:.1f} s, musique : {musique}")
