#!/usr/bin/env python3
"""Contrôle d'un découpage AVANT tournage (lancé par /ecris et /refais).

    python3 montage/verifie_decoupage.py <histoire> P<n>

Vérifie la grammaire et la DA de la série (types, transitions autorisées, rythme), le format
(35-45 plans, 85-95 s, ≥ 6 inserts, ≥ 4 gros plans de réaction, éclairs), un seul mot en
MAJUSCULES par réplique, la règle bouche (≤ 1,5 s de voix sur le gros plan du locuteur) et,
avec une estimation de la durée des répliques Grok (~2,6 mots/s, au moins 3 s), qu'une
réplique à l'écran (synchro fixe) ne démarre pas avant la fin de la précédente.
Code de sortie : 0 si aucune erreur.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from commun import SERIES  # noqa: E402
from da import charger_da  # noqa: E402
from grammaire import charger, ligne_de_temps, valider  # noqa: E402

PLANS = (35, 45)
DUREE = (85.0, 95.0)
MIN_INSERTS, MIN_REACTIONS = 6, 4
MOTS_PAR_S, DUREE_MIN_REPLIQUE = 2.6, 3.0
BOUCHE_MAX = 1.5


def duree_replique(texte: str) -> float:
    return max(DUREE_MIN_REPLIQUE, len(texte.split()) / MOTS_PAR_S)


def main():
    histoire, partie = sys.argv[1], sys.argv[2]
    n = int(partie.upper().lstrip("P"))
    serie = SERIES / histoire
    da = charger_da(serie)
    dec = charger(serie / f"P{n}" / "decoupage.json")
    plans = dec["plans"]
    v = valider(dec, da)
    err, av = list(v.erreurs), list(v.avertissements)
    tl = ligne_de_temps(dec)
    total = tl[-1]["fin"] if tl else 0
    if not PLANS[0] <= len(plans) <= PLANS[1]:
        err.append(f"**découpage** — {len(plans)} plans (visé {PLANS[0]}–{PLANS[1]})")
    if not DUREE[0] <= total <= DUREE[1]:
        err.append(f"**découpage** — {total:.1f} s de plans (visé {DUREE[0]:.0f}–{DUREE[1]:.0f} s)")
    ins = sum(p["type"] == "insert" for p in plans)
    rea = sum(p["type"] in ("gros_plan", "gros_plan_extreme") for p in plans)
    ecl = sum(p["transition_entree"] == "eclair" for p in plans)
    fl = sum(p["transition_entree"] == "flash_blanc" for p in plans)
    tr = da["transitions"]
    min_ecl = int(tr.get("min_eclairs", 3)) if "eclair" in tr["autorisees"] else 0
    for ok, msg in ((ins >= MIN_INSERTS, f"{ins} inserts (min {MIN_INSERTS})"),
                    (rea >= MIN_REACTIONS, f"{rea} gros plans de réaction (min {MIN_REACTIONS})"),
                    (ecl >= min_ecl, f"{ecl} éclairs (min {min_ecl}, DA)"),
                    (tr.get("max_flash_blanc") is None or fl <= int(tr["max_flash_blanc"]),
                     f"{fl} flash blanc (max {tr.get('max_flash_blanc')}, DA)")):
        if not ok:
            err.append(f"**découpage** — {msg}")

    # répliques : règle bouche + chevauchement estimé des répliques à l'écran (synchro fixe)
    fin_prec, id_prec = -1.0, None
    for i, p in enumerate(plans):
        t0 = tl[i]["debut"]
        for k, voix in enumerate(p["voix"]):
            persos = p.get("personnages") or []
            hc = voix.get("hors_champ")
            if hc is None:
                hc = bool(persos) and voix.get("locuteur") not in persos
            d = duree_replique(voix["texte"])
            debut = t0 + 0.15 if not hc else max(t0 + 0.15, fin_prec + 0.2)
            if not hc and debut < fin_prec - 0.05:
                err.append(f"**{p['id']}** — la réplique à l'écran démarre à {debut:.1f} s alors que "
                           f"{id_prec} dure jusqu'à ~{fin_prec:.1f} s (réplique Grok ≈ {d:.1f} s) → "
                           f"ajouter ou allonger des plans muets entre les deux")
            if not hc and p["type"] in ("gros_plan", "gros_plan_extreme") and p["duree"] - 0.15 > BOUCHE_MAX + 0.05:
                err.append(f"**{p['id']}** — règle bouche : {p['type']} du locuteur de {p['duree']} s "
                           f"→ 1,5 s maximum, la réplique continue hors champ")
            fin_prec, id_prec = debut + d, p["id"]
    reutilises = sum(1 for p in plans if Path(p.get("clip") or "").stem not in ("", p["id"])
                     and not p.get("flashback"))
    print(f"# Vérification du découpage — {histoire} P{n} (DA « {da['nom']} »)\n")
    print(f"{len(plans)} plans · {total:.1f} s · moyenne {total / max(1, len(plans)):.2f} s · {ins} inserts · "
          f"{rea} gros plans · {ecl} éclairs · {fl} flash · {reutilises} plans qui réutilisent un clip\n")
    for titre, liste in (("Erreurs", err), ("Avertissements", av)):
        print(f"## {titre}\n")
        print("\n".join(f"- {x}" for x in liste) or "- aucune")
        print()
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
