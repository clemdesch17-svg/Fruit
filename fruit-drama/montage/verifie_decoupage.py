#!/usr/bin/env python3
"""Contrôle d'un découpage AVANT tournage (lancé par /ecris et /refais).

    python3 montage/verifie_decoupage.py <histoire> P<n>

Erreurs (à corriger avant de livrer les prompts) :
- format : 35-45 plans, 85-95 s, chaque plan 1,5-3,5 s (4 s pour le dernier), type connu,
  jamais deux fois le même type d'affilée ;
- 1 plan = 1 clip (`clips/<id>.mp4`), un `decor` sur chaque plan (éclair = changement de lieu),
  rien qui modifierait l'image au montage (zoom_punch, vitesse, push_in) ;
- répliques : un seul mot clé en MAJUSCULES, règle bouche (≤ 1,5 s de gros plan du locuteur),
  et, avec une durée estimée de réplique Grok (~2,6 mots/s, au moins 3 s), pas de chevauchement
  ni de réplique coupée par la fin.
Avertissements : inserts, gros plans de réaction, durée moyenne visée par la DA (da.json).
Code de sortie : 0 si aucune erreur.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from commun import SERIES, TYPES, mot_est_vert  # noqa: E402

PLANS = (35, 45)
DUREE = (85.0, 95.0)
DUREE_PLAN, DUREE_DERNIER = (1.5, 3.5), 4.0
MIN_INSERTS, MIN_REACTIONS = 6, 4
MOTS_PAR_S, DUREE_MIN_REPLIQUE = 2.6, 3.0
BOUCHE_MAX = 1.5


def duree_replique(texte: str) -> float:
    return max(DUREE_MIN_REPLIQUE, len(texte.split()) / MOTS_PAR_S)


def main():
    histoire, partie = sys.argv[1], sys.argv[2]
    n = int(partie.upper().lstrip("P"))
    serie = SERIES / histoire
    da_f = serie / "da.json"
    rythme = json.loads(da_f.read_text(encoding="utf-8")).get("rythme", {}) if da_f.exists() else {}
    plans = json.loads((serie / f"P{n}" / "decoupage.json").read_text(encoding="utf-8"))["plans"]
    err, av = [], []
    t, fin_prec, id_prec = 0.0, -1.0, None
    for i, p in enumerate(plans):
        pid, d = p.get("id", f"#{i + 1}"), float(p.get("duree") or 0)
        lim = DUREE_DERNIER if i == len(plans) - 1 else DUREE_PLAN[1]
        if not DUREE_PLAN[0] <= d <= lim:
            err.append(f"**{pid}** — durée {d} s (entre {DUREE_PLAN[0]} et {lim} s)")
        if p.get("type") not in TYPES:
            err.append(f"**{pid}** — type « {p.get('type')} » inconnu ({', '.join(sorted(TYPES))})")
        elif i and p["type"] == plans[i - 1].get("type"):
            err.append(f"**{pid}** — même type que le plan précédent ({p['type']})")
        if p.get("clip") != f"clips/{pid}.mp4" and not p.get("flashback"):
            err.append(f"**{pid}** — clip « {p.get('clip')} » → 1 plan = 1 clip : clips/{pid}.mp4")
        if not p.get("decor"):
            err.append(f"**{pid}** — « decor » manquant (sert à placer les éclairs : changement de lieu)")
        for k, neutre in (("zoom_punch", None), ("vitesse", 1.0)):
            if p.get(k, neutre) != neutre:
                err.append(f"**{pid}** — « {k} » : le montage ne modifie pas l'image → l'écrire dans le prompt vidéo")
        if p.get("camera") == "push_in":
            err.append(f"**{pid}** — push_in : le mouvement se demande à Grok dans le prompt vidéo")
        persos = p.get("personnages") or []
        for voix in p.get("voix", []):
            cles = [m for m in voix["texte"].split() if mot_est_vert(m)]
            if len(cles) != 1:
                err.append(f"**{pid}** — « {voix['texte']} » : {len(cles)} mot(s) en MAJUSCULES (il en faut 1)")
            hc = voix.get("hors_champ")
            if hc is None:
                hc = bool(persos) and voix.get("locuteur") not in persos
            dr = duree_replique(voix["texte"])
            debut = t + 0.15 if not hc else max(t + 0.15, fin_prec + 0.2)
            if debut < fin_prec - 0.3:
                err.append(f"**{pid}** — la réplique démarre à {debut:.1f} s alors que celle de {id_prec} dure "
                           f"jusqu'à ~{fin_prec:.1f} s (réplique Grok ≈ {dr:.1f} s) → plans muets entre les deux")
            if not hc and p.get("type") in ("gros_plan", "gros_plan_extreme") and d - 0.15 > BOUCHE_MAX + 0.05:
                err.append(f"**{pid}** — règle bouche : {p['type']} du locuteur de {d} s → 1,5 s maximum")
            fin_prec, id_prec = debut + dr, pid
        t += d
    if fin_prec > t + 0.1:
        err.append(f"**{id_prec}** — la dernière réplique dépasse la fin de ~{fin_prec - t:.1f} s → allonger la fin")
    if not PLANS[0] <= len(plans) <= PLANS[1]:
        err.append(f"**découpage** — {len(plans)} plans (visé {PLANS[0]}–{PLANS[1]})")
    if not DUREE[0] <= t <= DUREE[1]:
        err.append(f"**découpage** — {t:.1f} s de plans (visé {DUREE[0]:.0f}–{DUREE[1]:.0f} s)")
    ins = sum(p.get("type") == "insert" for p in plans)
    rea = sum(p.get("type") in ("gros_plan", "gros_plan_extreme") for p in plans)
    if ins < MIN_INSERTS:
        av.append(f"**découpage** — {ins} inserts (conseillé : {MIN_INSERTS})")
    if rea < MIN_REACTIONS:
        av.append(f"**découpage** — {rea} gros plans (conseillé : {MIN_REACTIONS})")
    moy = t / max(1, len(plans))
    if rythme and abs(moy - float(rythme.get("duree_moyenne", moy))) > float(rythme.get("tolerance", 0.25)):
        av.append(f"**découpage** — durée moyenne {moy:.2f} s (DA : {rythme['duree_moyenne']} s)")
    eclairs = sum(1 for a, b in zip(plans, plans[1:]) if a.get("decor") != b.get("decor"))
    print(f"# Vérification du découpage — {histoire} P{n}\n")
    print(f"{len(plans)} plans · {t:.1f} s · moyenne {moy:.2f} s · {eclairs} changements de lieu (éclairs)\n")
    for titre, liste in (("Erreurs", err), ("Avertissements", av)):
        print(f"## {titre}\n")
        print("\n".join(f"- {x}" for x in liste) or "- aucune")
        print()
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
