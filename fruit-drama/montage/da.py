"""Direction artistique (DA) d'une série : series/<histoire>/da.json — pour les PROMPTS seulement.

Lue par /ecris et /refais : style, palette et lumière (collés dans chaque prompt image),
mouvements de caméra favoris / interdits (prompts vidéo), durée moyenne des plans, musique.
Le montage ne la lit pas : il ne modifie jamais l'image, et les sous-titres sont fixes
(Anton, blanc à contour noir, mot clé vert).

    python3 montage/da.py <histoire>      # affiche le bloc à coller dans les prompts image
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

DEFAUT: dict = {
    "nom": "par défaut",
    "image": {
        "style": "premium 3D animated movie, Pixar / DreamWorks quality",
        "palette": [],
        "lumiere": "cinematic lighting with a golden rim light",
        "bloc_prompt": None,        # None = construit depuis style + palette + lumière
    },
    "camera": {"favoris": [], "interdits": []},
    "rythme": {"duree_moyenne": 2.25, "tolerance": 0.25},
    "musique": [],                  # dossiers de assets/musique/ que /ecris met dans le découpage
    "signature": [],                # éléments récurrents à écrire dans les prompts
}


def _fusion(base: dict, ajout: dict) -> dict:
    res = copy.deepcopy(base)
    for k, v in (ajout or {}).items():
        res[k] = _fusion(res[k], v) if isinstance(v, dict) and isinstance(res.get(k), dict) else v
    return res


def charger_da(dossier_serie: Path) -> dict:
    f = dossier_serie / "da.json"
    return _fusion(DEFAUT, json.loads(f.read_text(encoding="utf-8")) if f.exists() else {})


def bloc_prompt_image(da: dict) -> str:
    """Phrase de DA ajoutée à chaque prompt image (Grok Image)."""
    im = da["image"]
    if im.get("bloc_prompt"):
        return im["bloc_prompt"]
    morceaux = [im["style"]]
    if im.get("palette"):
        morceaux.append("color palette dominated by " + ", ".join(im["palette"]))
    if im.get("lumiere"):
        morceaux.append(im["lumiere"])
    return ", ".join(morceaux)


if __name__ == "__main__":
    d = charger_da(Path(__file__).resolve().parent.parent / "series" / sys.argv[1])
    print(f"DA « {d['nom']} »\n\n{bloc_prompt_image(d)}")
