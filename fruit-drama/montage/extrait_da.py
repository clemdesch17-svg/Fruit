#!/usr/bin/env python3
"""Extrait monté de ~10 s pour comparer des directions artistiques (commande /da).

    python3 montage/extrait_da.py <histoire> --da series/<histoire>/da/propositions/A.json \
        --sortie series/<histoire>/da/propositions/A_extrait.mp4 [--clips c1.mp4,c2.mp4,…]

Monte, avec la DA donnée (étalonnage, rythme, transitions, sous-titres, musique, signature,
carte de fin), un petit enchaînement fait de clips déjà tournés de la série :
plan d'ouverture muet → réplique à l'écran (son natif Grok, règle bouche 1,5 s) → réaction
pendant que la réplique continue (L-cut) → changement de lieu → révélation → carte de fin.
Les mêmes clips servent à toutes les propositions : seule la DA change.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignement import _whisper  # noqa: E402
from commun import SERIES, lire_audio, normaliser_mot  # noqa: E402
from da import charger_da, sfx_signature_plan  # noqa: E402


def candidats(dossier: Path) -> list[Path]:
    clips = sorted(p for p in dossier.glob("P*/clips/*.mp4") if "_v" not in p.stem)
    clips += sorted(p for p in dossier.glob("episodes/*/rushes/*.mp4")
                    if "rejete" not in p.stem and "_v" not in p.stem)
    return clips


def ecouter(f: Path, cache: dict) -> list[dict]:
    """Mots bruts (avec casse et accents) et leurs temps, gardés en cache."""
    cle = f"v2:{f}:{f.stat().st_size}"
    if cle not in cache:
        try:
            sig = lire_audio(f, 16000)
        except Exception:
            sig = []
        mots = []
        if len(sig) > 1600:
            segs, _ = _whisper().transcribe(sig, language="fr", beam_size=5, word_timestamps=True,
                                            condition_on_previous_text=False)
            mots = [{"mot": w.word, "debut": float(w.start), "fin": float(w.end)}   # espaces d'origine gardés
                    for s in segs for w in (s.words or []) if w.word.strip()]
        cache[cle] = mots
    return cache[cle]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("histoire")
    ap.add_argument("--da", required=True, help="fichier JSON de la DA à essayer")
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--clips", help="clips à utiliser (séparés par des virgules) ; sinon choisis automatiquement")
    a = ap.parse_args()

    serie = SERIES / a.histoire
    da_f = Path(a.da).resolve()
    da = charger_da(serie, da_f)
    cache_f = serie / "da" / ".ecoute.json"
    cache_f.parent.mkdir(parents=True, exist_ok=True)
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}

    sources = [Path(x).resolve() for x in a.clips.split(",")] if a.clips else candidats(serie)[:10]
    if len(sources) < 3:
        sys.exit("Pas assez de clips déjà tournés dans la série (il en faut au moins 3).")
    ecoutes = {f: ecouter(f, cache) for f in sources}
    cache_f.write_text(json.dumps(cache, ensure_ascii=False))
    # la réplique : le clip où l'on entend une phrase complète de 8 à 16 mots
    parlants = sorted((f for f in sources if 6 <= len(ecoutes[f]) <= 18),
                      key=lambda f: abs(len(ecoutes[f]) - 11))
    if not parlants:
        sys.exit("Aucun clip avec une réplique audible : impossible de montrer les sous-titres.")
    parole = parlants[0]
    muets = sorted((f for f in sources if f != parole), key=lambda f: len(ecoutes[f]))[:4]
    while len(muets) < 4:
        muets.append(muets[len(muets) % max(1, len(muets))])

    # plans : rythme et transitions de la DA
    moy = float(da["rythme"]["duree_moyenne"])
    tr = set(da["transitions"]["autorisees"])
    eclair = "eclair" if "eclair" in tr else "coupe"
    flash = "flash_blanc" if "flash_blanc" in tr else "coupe"
    d = lambda k=1.0: round(min(3.5, max(1.5, moy * k)), 2)  # noqa: E731
    mots = ecoutes[parole]
    cle = max(range(len(mots)), key=lambda k: len(normaliser_mot(mots[k]["mot"])))
    # whisper colle « -la » ou « 'ai » au mot d'avant grâce aux espaces d'origine
    texte = "".join(m["mot"].upper() if k == cle else m["mot"].lower() if k else m["mot"]
                    for k, m in enumerate(mots)).strip()
    plans = [
        {"id": "P1-01", "clip": "clips/P1-01.mp4", "duree": d(), "type": "ensemble"},
        # la réplique Grok dure ~3-5 s : le plan qui la porte la montre presque en entier
        {"id": "P1-02", "clip": "clips/P1-02.mp4", "duree": round(min(3.5, max(1.5, mots[-1]["fin"] - mots[0]["debut"] + 0.3)), 2),
         "type": "gros_plan",
         "voix": [{"fichier": "voix/P1-V01.wav", "locuteur": "", "texte": texte}]},
        {"id": "P1-03", "clip": "clips/P1-03.mp4", "duree": d(), "type": "insert"},
        {"id": "P1-04", "clip": "clips/P1-04.mp4", "duree": d(), "type": "plan_moyen",
         "transition_entree": eclair},
        {"id": "P1-05", "clip": "clips/P1-05.mp4", "duree": d(1.2), "type": "contre_plongee",
         "transition_entree": flash, "silence_avant": 0.5},
    ]
    for k, p in enumerate(plans):            # bruitages signature, comme /ecris les écrit
        p["sfx"] = sfx_signature_plan(da, p, k == 0)
        if not p.get("voix"):                # ces rushes contiennent d'autres répliques : son coupé
            p["flashback"] = True
    tmp = SERIES / f"_da-{a.histoire}-{da_f.stem}"
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "P1" / "clips").mkdir(parents=True)
    shutil.copy(da_f, tmp / "da.json")
    for k, f in enumerate([muets[0], parole, muets[1], muets[2], muets[3]], 1):
        (tmp / "P1" / "clips" / f"P1-{k:02d}.mp4").symlink_to(f)
    (tmp / "P1" / "decoupage.json").write_text(json.dumps(
        {"histoire": tmp.name, "partie": 1, "plans": plans}, ensure_ascii=False, indent=1), encoding="utf-8")
    (tmp / "P1" / "voix.json").write_text(json.dumps({"P1-V01": {
        "source": "clip", "clip": "clips/P1-02.mp4", "debut": mots[0]["debut"], "fin": mots[-1]["fin"],
        "taux": 1.0}}), encoding="utf-8")

    from monte_episode import Monteur
    final = Monteur(tmp.name, "P1").monter()
    sortie = Path(a.sortie)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(final, sortie)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"EXTRAIT : {sortie}  (DA « {da['nom']} », réplique : « {texte} », clips : "
          f"{', '.join(f.name for f in [muets[0], parole, muets[1], muets[2], muets[3]])})")


if __name__ == "__main__":
    main()
