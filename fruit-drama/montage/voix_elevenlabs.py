#!/usr/bin/env python3
"""Option A : génère les voix d'une partie avec ElevenLabs (modèle eleven_v3).

    python3 montage/voix_elevenlabs.py <histoire> P<n> --estimer      # coût en caractères, rien n'est dépensé
    python3 montage/voix_elevenlabs.py <histoire> P<n> --generer      # génère les voix manquantes
    python3 montage/voix_elevenlabs.py <histoire> P<n> --generer --refaire P3-V05.mp3
    python3 montage/voix_elevenlabs.py --voix-dispo                   # voix du compte (pour bible.json)

Source : series/<histoire>/P<n>/P<n>_voix_a_generer.csv (fichier;personnage;texte_elevenlabs_a_coller;…)
Voix fixe par personnage : series/<histoire>/bible.json →
    "personnages": {"pato": {"voix_elevenlabs": "<voice_id>", "stabilite": 0.5}, …}
(eleven_v3 n'accepte que 0.0 = créatif, 0.5 = naturel, 1.0 = stable.)

Clé : variable ELEVENLABS_API_KEY, ou fruit-drama/.env (jamais commité). Si la clé a été
enregistrée dans l'environnement cloud (formulaire sécurisé), le proxy l'ajoute tout seul.
Chaque voix est demandée « with-timestamps » : le fichier <voix>.timestamps.json sert ensuite
à caler les sous-titres au caractère près (alignement.py le lit en priorité).
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from commun import RACINE, SERIES  # noqa: E402

MODELE = "eleven_v3"
BASE = os.environ.get("ELEVENLABS_BASE_URL", "https://api.elevenlabs.io")
STABILITES = (0.0, 0.5, 1.0)


def cle() -> str:
    if os.environ.get("ELEVENLABS_API_KEY"):
        return os.environ["ELEVENLABS_API_KEY"]
    env = RACINE / ".env"
    if env.exists():
        for ligne in env.read_text(encoding="utf-8").splitlines():
            if ligne.strip().startswith("ELEVENLABS_API_KEY="):
                return ligne.split("=", 1)[1].strip().strip('"\'')
    return "cle-injectee-par-le-proxy"     # remplacée par le proxy si la clé est enregistrée côté cloud


class ErreurAPI(Exception):
    pass


def appel(methode: str, chemin: str, corps: dict | None = None, brut: bool = False):
    req = urllib.request.Request(BASE + chemin, method=methode,
                                 data=json.dumps(corps).encode() if corps is not None else None,
                                 headers={"xi-api-key": cle(), "Content-Type": "application/json",
                                          "Accept": "audio/mpeg" if brut else "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
            return data if brut else json.loads(data)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:400]
        if e.code in (401, 403):
            raise SystemExit(f"ElevenLabs refuse la clé ({e.code}) : {detail}\n→ clé absente ou invalide.")
        if e.code == 429:
            raise SystemExit(f"ElevenLabs : quota ou limite atteinte (429) : {detail}")
        raise ErreurAPI(f"erreur {e.code} sur {chemin} : {detail}")
    except urllib.error.URLError as e:
        raise SystemExit(f"ElevenLabs injoignable ({e.reason}) : réseau bloqué ?")


def lignes(histoire: str, n: int) -> tuple[list[dict], dict, Path]:
    d = SERIES / histoire / f"P{n}"
    f = d / f"P{n}_voix_a_generer.csv"
    if not f.exists():
        raise SystemExit(f"CSV absent : {f} (dépose P{n}_voix_a_generer.csv dans l'inbox et lance /range)")
    rows = list(csv.DictReader(f.open(encoding="utf-8"), delimiter=";"))
    bible_f = SERIES / histoire / "bible.json"
    bible = json.loads(bible_f.read_text(encoding="utf-8")) if bible_f.exists() else {}
    return rows, bible.get("personnages", {}), d / "voix"


def estimer(histoire: str, n: int, refaire: set[str]) -> tuple[list[dict], int]:
    rows, persos, voix = lignes(histoire, n)
    a_faire = [r for r in rows if r["fichier"] in refaire or not (voix / r["fichier"]).exists()]
    total = sum(len(r["texte_elevenlabs_a_coller"]) for r in a_faire)
    sans_voix = sorted({r["personnage"] for r in a_faire if not persos.get(r["personnage"], {}).get("voix_elevenlabs")})
    print(f"P{n} : {len(a_faire)} voix à générer sur {len(rows)}, {total} caractères "
          f"(balises d'émotion comprises), modèle {MODELE}.")
    for r in a_faire:
        print(f"  {r['fichier']:12} {r['personnage']:13} {len(r['texte_elevenlabs_a_coller']):4} car.  "
              f"{r['texte_elevenlabs_a_coller']}")
    if sans_voix:
        print(f"⚠ Personnages sans voix_elevenlabs dans bible.json : {', '.join(sans_voix)}")
    return a_faire, total


def generer(histoire: str, n: int, refaire: set[str]):
    a_faire, _ = estimer(histoire, n, refaire)
    _, persos, voix = lignes(histoire, n)
    manque = sorted({r["personnage"] for r in a_faire if not persos.get(r["personnage"], {}).get("voix_elevenlabs")})
    if manque:
        raise SystemExit(f"Impossible : pas de voix_elevenlabs pour {', '.join(manque)} dans bible.json "
                         f"(--voix-dispo pour voir les voix du compte).")
    voix.mkdir(parents=True, exist_ok=True)
    for r in a_faire:
        p = persos[r["personnage"]]
        stab = float(p.get("stabilite", 0.5))
        stab = min(STABILITES, key=lambda s: abs(s - stab))
        corps = {"text": r["texte_elevenlabs_a_coller"], "model_id": MODELE, "voice_settings": {"stability": stab}}
        vid = p["voix_elevenlabs"]
        mp3 = voix / r["fichier"]
        try:
            rep = appel("POST", f"/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128", corps)
            mp3.write_bytes(base64.b64decode(rep["audio_base64"]))
            ts = {k: rep[k] for k in ("alignment", "normalized_alignment") if rep.get(k)}
            if ts:
                mp3.with_suffix(".timestamps.json").write_text(json.dumps(ts, ensure_ascii=False), encoding="utf-8")
        except ErreurAPI as e:   # timestamps refusés : audio seul, les sous-titres passeront par whisper
            print(f"  (timestamps indisponibles : {e} → audio seul)")
            try:
                mp3.write_bytes(appel("POST", f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128", corps, brut=True))
            except ErreurAPI as e2:
                raise SystemExit(f"ElevenLabs : {e2}")
        print(f"  ✓ {r['fichier']} ({r['personnage']}, stabilité {stab})")
    print(f"{len(a_faire)} voix générées dans {voix}")


def voix_dispo():
    try:
        rep = appel("GET", "/v1/voices")
    except ErreurAPI as e:
        raise SystemExit(f"ElevenLabs : {e}")
    for v in rep.get("voices", []):
        print(f"{v['voice_id']}  {v.get('name', '')}  {v.get('labels', {})}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("histoire", nargs="?")
    ap.add_argument("partie", nargs="?")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--estimer", action="store_true")
    g.add_argument("--generer", action="store_true")
    g.add_argument("--voix-dispo", action="store_true")
    ap.add_argument("--refaire", nargs="*", default=[], help="fichiers à régénérer même s'ils existent")
    a = ap.parse_args()
    if a.voix_dispo:
        return voix_dispo()
    n = int(a.partie.upper().lstrip("P"))
    if a.estimer:
        estimer(a.histoire, n, set(a.refaire))
    else:
        generer(a.histoire, n, set(a.refaire))


if __name__ == "__main__":
    main()
