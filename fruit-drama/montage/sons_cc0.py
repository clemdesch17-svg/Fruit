#!/usr/bin/env python3
"""Remplit les banques de sons vides avec des sons CC0 (domaine public) de Freesound.

    python3 montage/sons_cc0.py            # seulement les dossiers vides
    python3 montage/sons_cc0.py --tout     # complète aussi les dossiers déjà remplis

Recherche Freesound filtrée « Creative Commons 0 », téléchargement des aperçus MP3 haute
qualité (pas besoin de clé API), licence revérifiée sur la page de chaque son, crédits
notés dans assets/CREDITS_sons.csv. Si le réseau bloque, le script le dit (code 3).
"""
from __future__ import annotations

import argparse
import csv
import html
import re
import sys
import time
import urllib.parse
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from commun import ASSETS, MUSIQUE, SFX  # noqa: E402

# catégorie -> (dossier, requêtes, durée min, durée max, nombre voulu)
BANQUES = {
    "whoosh": (SFX / "whoosh", ["whoosh", "swoosh fast"], 0.2, 2.5, 6),
    "boom": (SFX / "boom", ["cinematic boom", "trailer hit"], 0.8, 6, 5),
    "heartbeat": (SFX / "heartbeat", ["heartbeat"], 1, 12, 4),
    "crowd": (SFX / "crowd", ["stadium crowd cheer", "crowd cheering"], 3, 40, 5),
    "impact": (SFX / "impact", ["kick ball", "punch impact"], 0.1, 2, 6),
    "notification": (SFX / "notification", ["phone notification"], 0.2, 3, 4),
    "tension": (MUSIQUE / "tension", ["tension music loop", "suspense music"], 20, 240, 3),
    "epique": (MUSIQUE / "epique", ["epic music", "epic orchestral loop"], 20, 240, 3),
    "triste": (MUSIQUE / "triste", ["sad piano", "sad music"], 20, 240, 3),
    "victoire": (MUSIQUE / "victoire", ["victory music", "triumphant fanfare"], 8, 240, 3),
}
EXT = {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac"}
UA = {"User-Agent": "Mozilla/5.0 (fruitdrama-montage)"}
CREDITS = ASSETS / "CREDITS_sons.csv"


def get(url: str, binaire: bool = False):
    """GET avec 4 essais : Freesound renvoie parfois 403/429 quand on enchaîne les requêtes."""
    for essai in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            return data if binaire else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code not in (403, 429, 503) or essai == 3:
                raise
            time.sleep(5 * (essai + 1))


def chercher(requete: str, dmin: float, dmax: float) -> list[dict]:
    filtre = f'license:"Creative Commons 0" duration:[{dmin} TO {dmax}]'
    url = ("https://freesound.org/search/?" +
           urllib.parse.urlencode({"q": requete, "f": filtre, "s": "Rating desc"}))
    page = get(url)
    res = []
    for bloc in page.split('class="bw-search__result"')[1:]:
        def attr(nom):
            m = re.search(rf'data-{nom}="([^"]*)"', bloc)
            return html.unescape(m.group(1)) if m else ""
        if attr("mp3"):
            res.append({"id": attr("sound-id"), "auteur": attr("username"), "titre": attr("title"),
                        "duree": float(attr("duration") or 0), "mp3": attr("mp3").replace("-lq.mp3", "-hq.mp3")})
    return res


def licence_cc0(s: dict) -> bool:
    page = get(f"https://freesound.org/people/{s['auteur']}/sounds/{s['id']}/")
    return "publicdomain/zero" in page


def noter(credit: dict) -> None:
    """Crédit écrit tout de suite : un téléchargement interrompu ne laisse pas de son sans crédit."""
    neuf = not CREDITS.exists()
    with CREDITS.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(credit))
        if neuf:
            w.writeheader()
        w.writerow(credit)


def remplir(tout: bool) -> int:
    deja = set()
    if CREDITS.exists():
        deja = {r["id"] for r in csv.DictReader(CREDITS.open(encoding="utf-8"))}
    bilan = []
    for cat, (dossier, requetes, dmin, dmax, voulu) in BANQUES.items():
        dossier.mkdir(parents=True, exist_ok=True)
        presents = [f for f in dossier.iterdir() if f.suffix.lower() in EXT]
        if presents and not tout:
            bilan.append(f"{cat} : déjà {len(presents)} fichier(s), ignoré")
            continue
        manque, ok = voulu - len(presents), 0
        for q in requetes:
            if ok >= manque:
                break
            for s in chercher(q, dmin, dmax):
                if ok >= manque:
                    break
                if s["id"] in deja or not licence_cc0(s):
                    continue
                cible = dossier / f"fs{s['id']}_{re.sub(r'[^a-z0-9]+', '_', s['titre'].lower())[:30]}.mp3"
                cible.write_bytes(get(s["mp3"], binaire=True))
                deja.add(s["id"])
                noter({"id": s["id"], "categorie": cat, "fichier": str(cible.relative_to(ASSETS)),
                                 "titre": s["titre"], "auteur": s["auteur"], "licence": "CC0 1.0",
                       "source": f"https://freesound.org/people/{s['auteur']}/sounds/{s['id']}/"})
                ok += 1
                time.sleep(1.5)
        bilan.append(f"{cat} : {ok} son(s) CC0 ajouté(s)" + ("" if ok >= manque else f" (voulu {manque})"))
    print("\n".join(bilan))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tout", action="store_true")
    a = ap.parse_args()
    try:
        sys.exit(remplir(a.tout))
    except OSError as e:  # URLError, timeouts, refus du proxy
        print(f"RÉSEAU BLOQUÉ : impossible de joindre Freesound ({e}). "
              f"Dépose un zip de sons libres dans fruit-drama/inbox/ et relance /range.")
        sys.exit(3)
