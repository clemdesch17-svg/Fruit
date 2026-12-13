#!/usr/bin/env python3
"""Contrôle court d'une partie montée : durée totale, plans manquants, voix mal reconnues.

    python3 montage/controle_episode.py <histoire> P<n>

Lit build/timeline.json (écrit par monte_episode.py) et écrit export/P<n>_rapport.md.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignement import pourcent  # noqa: E402
from commun import SERIES, duree_media  # noqa: E402

TAUX_MIN = 0.85     # sous ce taux de mots reconnus, la réplique est probablement écorchée par Grok


def main():
    histoire, partie = sys.argv[1], sys.argv[2]
    n = int(partie.upper().lstrip("P"))
    dossier = SERIES / histoire / f"P{n}"
    tl = json.loads((dossier / "build" / "timeline.json").read_text(encoding="utf-8"))
    duree = duree_media(Path(tl["final"]))
    mal = [v for v in tl["voix"] if v["taux"] is not None and v["taux"] < TAUX_MIN]
    L = [f"# P{n} — contrôle", "",
         f"- **Durée totale** : {duree:.1f} s ({tl['plans']} plans)",
         "- **Plans manquants** : " + (", ".join(tl["manquants"]) if tl["manquants"] else "aucun"),
         "- **Voix mal reconnues** (sous 85 %, à régénérer dans Grok) : " + ("aucune" if not mal else "")]
    for v in mal:
        L.append(f"  - 🔴 {v['id']} ({v['plan']}) {pourcent(v['taux'])} — non reconnus : "
                 f"{', '.join(v['non_reconnus']) or '?'} — « {v['texte']} »")
    if tl["avertissements"]:
        L += ["", "À regarder :"] + [f"- {a}" for a in tl["avertissements"]]
    rapport = dossier / "export" / f"P{n}_rapport.md"
    rapport.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
