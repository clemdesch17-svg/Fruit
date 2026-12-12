"""Direction artistique (DA) d'une série : series/<histoire>/da.json.

Lue par /ecris et /refais : bloc image des prompts, caméra, rythme, transitions, musique,
bruitages et signature (ils sont écrits dans le découpage).
Au montage, la DA ne règle QUE les textes : sous-titres et carte de fin. Elle ne modifie
jamais l'image (aucun étalonnage, aucun filtre) : les clips gardent leurs couleurs Grok.
Toute clé absente prend la valeur par défaut ci-dessous (= la grammaire de base de la chaîne).
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

DEFAUT: dict = {
    "nom": "par défaut",
    "image": {
        "style": "premium 3D animated movie, Pixar / DreamWorks quality",
        "palette": [],
        "lumiere": "cinematic lighting with a golden rim light",
        "bloc_prompt": None,        # None = construit depuis style + palette + lumière
    },
    "camera": {"favoris": [], "interdits": []},   # mouvements écrits dans les prompts vidéo
    "rythme": {"duree_moyenne": 2.25, "tolerance": 0.25},
    "transitions": {
        "autorisees": ["coupe", "eclair", "flash_blanc"],
        "regles": {"eclair": "à chaque changement de lieu", "flash_blanc": "sur 1 ou 2 révélations"},
        "min_eclairs": 3,
        "max_flash_blanc": None,
    },
    "sous_titres": {
        "police": "Anton", "taille": 134, "couleur_texte": "#FFFFFF", "couleur_mot_cle": "#39FF14",
        "position": 0.667,          # hauteur du centre des sous-titres (fraction de l'image)
        "animation": "pop",         # pop | fondu | glisse | aucune
    },
    # son : choisi à l'écriture du découpage (champs « musique » et « sfx » des plans)
    "son": {
        "musique": [],              # dossiers de assets/musique/ autorisés pour la série
        "musique_par_defaut": None,  # piste mise par /ecris quand une scène n'en demande pas d'autre
        "sfx_signature": [],        # catégories de assets/sfx/ qui font la « couleur » sonore
    },
    "habillage": {
        "carte_fin": "PARTIE {n}", "couleur_titre": "#FFFFFF", "police_titre": "Anton",
        "miniature": "",
    },
    # éléments récurrents, appliqués par /ecris dans le découpage et les prompts :
    #                       {"type": "ouverture", "description": …}
    #                       {"type": "son", "quand": "ouverture|silence_avant|eclair|fin", "sfx": <catégorie>, "gain_db": -6}
    #                       {"type": "mot_cle_locuteur", "locuteurs": [...], "couleur": "#FFD700"}
    "signature": [],
}

ANIMATIONS = {"pop", "fondu", "glisse", "aucune"}


def _fusion(base: dict, ajout: dict) -> dict:
    res = copy.deepcopy(base)
    for k, v in (ajout or {}).items():
        res[k] = _fusion(res[k], v) if isinstance(v, dict) and isinstance(res.get(k), dict) else v
    return res


def charger_da(dossier_serie: Path, fichier: Path | None = None) -> dict:
    """da.json de la série fusionné avec les défauts. Compatibilité : police / taille /
    couleur du mot vert lues dans bible.json si da.json ne les donne pas."""
    f = fichier or dossier_serie / "da.json"
    brut = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    bible_f = dossier_serie / "bible.json"
    if bible_f.exists():
        b = json.loads(bible_f.read_text(encoding="utf-8"))
        st = brut.setdefault("sous_titres", {})
        for cle_b, cle_da in (("police", "police"), ("taille_sous_titres", "taille"),
                              ("couleur_mot_vert", "couleur_mot_cle")):
            if cle_b in b and cle_da not in st:
                st[cle_da] = b[cle_b]
    da = _fusion(DEFAUT, brut)
    da["_fichier"] = str(f) if f.exists() else None
    return da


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


def couleur_mot_cle(da: dict, locuteur: str) -> str:
    for s in da["signature"]:
        if s.get("type") == "mot_cle_locuteur" and locuteur in s.get("locuteurs", []):
            return s["couleur"]
    return da["sous_titres"]["couleur_mot_cle"]


def signatures_son(da: dict, quand: str) -> list[dict]:
    return [s for s in da["signature"] if s.get("type") == "son" and s.get("quand") == quand]


def sfx_signature_plan(da: dict, plan: dict, premier: bool = False) -> list[dict]:
    """Bruitages signature que /ecris écrit dans les « sfx » d'un plan du découpage
    (le montage ne lit plus la signature : il pose ce que dit le découpage)."""
    quand = (["ouverture"] if premier else []) + (["silence_avant"] if plan.get("silence_avant") else []) \
        + (["eclair"] if plan.get("transition_entree") == "eclair" else [])
    return [{"categorie": sg["sfx"], "gain_db": sg.get("gain_db", -6.0),
             "debut_dans_plan": float(sg.get("decalage", 0.0))}
            for q in quand for sg in signatures_son(da, q)]


def valider_da(da: dict) -> list[str]:
    err = []
    if da["sous_titres"]["animation"] not in ANIMATIONS:
        err.append(f"sous_titres.animation inconnue : {da['sous_titres']['animation']} ({', '.join(sorted(ANIMATIONS))})")
    for t in da["transitions"]["autorisees"]:
        if t not in ("coupe", "eclair", "flash_blanc"):
            err.append(f"transition inconnue dans la DA : {t}")
    if not 1.5 <= float(da["rythme"]["duree_moyenne"]) <= 3.5:
        err.append("rythme.duree_moyenne hors de 1,5–3,5 s")
    return err


def prompt_test_image(da: dict, bible: dict, persos: list[str] | None = None, decor: str | None = None,
                      action: str | None = None) -> str:
    """Prompt Grok Image (9:16) d'une image de test de la DA : 2 personnages de la planche dans
    un décor de la bible, avec le bloc de la DA. Sert à comparer deux DA sur la même scène."""
    ps = bible.get("personnages", {})
    ids = persos or [k for k, p in ps.items() if p.get("positions")][:2]
    noms = []
    for k in ids:
        pos = ps[k].get("positions") or {}
        noms.append(pos.get("apres") or pos.get("unique") or pos.get("defaut") or next(iter(pos.values()), k))
    decors = bible.get("decors", {})
    lieu = decors.get(decor) if decor else next(iter(decors.values()), "")
    regles = bible.get("regles_image", {})
    morceaux = [
        "Create one single vertical 9:16 image, no comment. image1 = the CASTING SHEET.",
        "Use only " + " and ".join(noms) + ". Keep each character exactly as on the sheet"
        + (f" ({regles['perso']})" if regles.get("perso") else "") + ".",
        "SHOT: dramatic medium two-shot, slightly low angle, "
        + (action or "the two characters face each other, tense, one about to speak, intense expressions")
        + (f", in {lieu}" if lieu else "") + ".",
        # la DA vient après le décor : sa lumière et sa palette l'emportent sur celles du lieu
        "STYLE AND LIGHT (they override the location's light): " + bloc_prompt_image(da) + ".",
        "Nobody looks at the camera.",
        regles.get("sans_logo", ""),
        regles.get("sans_texte", "No text, no letters, no numbers, no brand logos."),
    ]
    return " ".join(m for m in morceaux if m)


if __name__ == "__main__":
    import argparse
    import sys
    ap = argparse.ArgumentParser(description="Affiche la DA d'une série ou le prompt de son image de test.")
    ap.add_argument("histoire")
    ap.add_argument("--da", type=Path, help="fichier DA (défaut : series/<histoire>/da.json)")
    ap.add_argument("--prompt-test", action="store_true", help="prompt Grok Image de l'image de test")
    ap.add_argument("--persos", nargs="*")
    ap.add_argument("--decor")
    a = ap.parse_args()
    serie = Path(__file__).resolve().parent.parent / "series" / a.histoire
    d = charger_da(serie, a.da)
    for e in valider_da(d):
        print("⚠️", e, file=sys.stderr)
    if a.prompt_test:
        bible = json.loads((serie / "bible.json").read_text(encoding="utf-8"))
        print(prompt_test_image(d, bible, a.persos, a.decor))
    else:
        print(f"DA « {d['nom']} » ({d.get('_fichier', 'défauts')})")
        print("Bloc image :", bloc_prompt_image(d))
        print("Sous-titres :", d["sous_titres"])
