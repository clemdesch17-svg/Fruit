#!/usr/bin/env python3
"""Contrôle d'une partie montée : export/P<n>_rapport.md + export/P<n>_planche.jpg.

    python3 montage/controle_episode.py <histoire> P<n>

Lit build/timeline.json (écrit par monte_episode.py) et la vidéo finale.
Chaque écart est noté avec l'id du plan et la correction proposée.
Code de sortie : 0 si tout est OK, 1 s'il reste des KO.
"""
from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignement import pourcent  # noqa: E402
from commun import (DUREE_MAX, DUREE_MAX_FINAL, FINAL_LUFS, FINAL_TP, MOYENNE_MAX,  # noqa: E402
                    MOYENNE_MIN, SERIES, lire_images, mesure_lufs, run)

DUREE_EPISODE = (85.0, 95.0)
MIN_INSERTS, MIN_REACTIONS, MIN_ECLAIRS = 6, 4, 3
TAUX_MIN = 0.85           # mots reconnus par whisper : en dessous, mot probablement écorché par Grok
BOUCHE_MAX = 1.5          # secondes de parole max sur le gros plan du locuteur (règle bouche)
SILENCE_MAX = 0.6
SEUIL_MOUVEMENT_OUVERTURE = 0.3


def plan_a(t: float, plans: list[dict]) -> str:
    for p in plans:
        if p["debut"] <= t < p["fin"]:
            return p["id"]
    return "fin"


def silences(final: Path) -> list[tuple[float, float]]:
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af",
                        f"silencedetect=noise=-45dB:d={SILENCE_MAX}", "-f", "null", "-"],
                       capture_output=True)
    txt = p.stderr.decode(errors="replace")
    deb = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", txt)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", txt)]
    return list(zip(deb, fin + [math.inf] * (len(deb) - len(fin))))


def planche(final: Path, sortie: Path, duree: float):
    n = int(duree // 1.5) + 1
    cols = 6
    lignes = math.ceil(n / cols)
    run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vf",
         "fps=1/1.5,scale=270:-1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
         "text='%{pts\\:hms}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6,"
         f"tile={cols}x{lignes}:padding=4:color=black", "-frames:v", "1", "-q:v", "3", str(sortie)])


def controler(histoire: str, partie: str) -> int:
    n = int(partie.upper().lstrip("P"))
    dossier = SERIES / histoire / f"P{n}"
    tl = json.loads((dossier / "build" / "timeline.json").read_text(encoding="utf-8"))
    final = Path(tl["final"])
    plans = tl["plans"]
    ko, ok = [], []

    def verif(cond: bool, titre: str, detail: str, ecarts: list[str] | None = None):
        (ok if cond else ko).append((titre, detail, ecarts or []))

    # 1. durées
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                   str(final)]).stdout.decode())
    verif(DUREE_EPISODE[0] <= d <= DUREE_EPISODE[1], "Durée totale",
          f"{d:.1f} s (visée {DUREE_EPISODE[0]:.0f}–{DUREE_EPISODE[1]:.0f} s)",
          [] if DUREE_EPISODE[0] <= d <= DUREE_EPISODE[1] else
          [f"**découpage** — {'ajouter' if d < DUREE_EPISODE[0] else 'retirer'} environ "
           f"{abs(d - sum(DUREE_EPISODE) / 2):.0f} s de plans"])
    durees = [p["duree"] for p in plans]
    moy = sum(durees) / len(durees)
    da = tl.get("da_controle") or {}
    lo, hi = MOYENNE_MIN, MOYENNE_MAX
    if da.get("rythme"):
        c, tol = float(da["rythme"]["duree_moyenne"]), float(da["rythme"]["tolerance"])
        lo, hi = round(c - tol, 2), round(c + tol, 2)
    verif(lo <= moy <= hi, "Durée moyenne des plans (rythme de la DA)",
          f"{moy:.2f} s (visée {lo}–{hi} s, DA « {tl.get('da', 'par défaut')} »), {len(plans)} plans")
    trop = [f"**{p['id']}** — {p['duree']:.2f} s → couper en deux plans de types différents"
            for i, p in enumerate(plans)
            if p["duree"] > (DUREE_MAX_FINAL if i == len(plans) - 1 else DUREE_MAX) + 0.01]
    verif(not trop, "Durée maximale des plans", f"max {max(durees):.2f} s", trop)

    # 2. grammaire des types et transitions
    doubles = [f"**{b['id']}** — même type que {a['id']} ({b['type']}) → changer le type dans le découpage"
               for a, b in zip(plans, plans[1:]) if a["type"] == b["type"]]
    verif(not doubles, "Pas deux types identiques à la suite", f"{len(doubles)} répétition(s)", doubles)
    nb = {t: sum(p["type"] == t for p in plans) for t in {p["type"] for p in plans}}
    ins = nb.get("insert", 0)
    rea = nb.get("gros_plan", 0) + nb.get("gros_plan_extreme", 0)
    ecl = sum(p["transition_entree"] == "eclair" for p in plans)
    flashs = sum(p["transition_entree"] == "flash_blanc" for p in plans)
    tr = da.get("transitions") or {}
    min_ecl = int(tr.get("min_eclairs", MIN_ECLAIRS)) if "eclair" in tr.get("autorisees", ["eclair"]) else 0
    max_flash = tr.get("max_flash_blanc")
    verif(ins >= MIN_INSERTS, f"Au moins {MIN_INSERTS} inserts", f"{ins}",
          [] if ins >= MIN_INSERTS else [f"**découpage** — ajouter {MIN_INSERTS - ins} insert(s)"])
    verif(rea >= MIN_REACTIONS, f"Au moins {MIN_REACTIONS} gros plans de réaction",
          f"{rea} (gros_plan + gros_plan_extreme)",
          [] if rea >= MIN_REACTIONS else [f"**découpage** — ajouter {MIN_REACTIONS - rea} gros plan(s) de réaction"])
    verif(ecl >= min_ecl, f"Au moins {min_ecl} transitions éclair (DA)", f"{ecl}",
          [] if ecl >= min_ecl else [f"**découpage** — passer {min_ecl - ecl} changement(s) de lieu en « eclair »"])
    if max_flash is not None:
        verif(flashs <= int(max_flash), f"Au plus {max_flash} flash blanc (DA)", f"{flashs}",
              [] if flashs <= int(max_flash) else ["**découpage** — garder le flash blanc pour les plus grosses révélations"])

    # 3. silences non voulus (hors noir + carte de fin, hors silences marqués silence_avant)
    voulus = [(v["debut"] - v["silence_avant"] - 0.3, v["debut"] + 0.2)
              for v in tl["voix"] if v.get("silence_avant")]
    sil = []
    for a, b in silences(final):
        b = min(b, tl["fin_plans"])
        if b - a < SILENCE_MAX:
            continue
        if any(va <= a and b <= vb for va, vb in voulus):
            continue
        sil.append(f"**{plan_a(a, plans)}** — silence de {b - a:.2f} s à {a:.2f} s → "
                   f"rapprocher la voix suivante, ajouter musique/SFX, ou marquer silence_avant")
    verif(not sil, f"Pas de silence non voulu de plus de {SILENCE_MAX} s", f"{len(sil)} trouvé(s)", sil)

    # 4. niveau final
    try:
        m = mesure_lufs(final)
        li, tp = m["input_i"], m["input_tp"]
        verif(abs(li - FINAL_LUFS) <= 1.0 and tp <= FINAL_TP + 0.3, "Niveau final",
              f"{li:.1f} LUFS intégré (visé {FINAL_LUFS} ±1), true peak {tp:.1f} dBTP (max {FINAL_TP})")
    except RuntimeError:
        verif(False, "Niveau final", "pas de piste audio")

    # 5. voix <-> sous-titres
    ecarts = []
    voix_st = {e["voix"] for e in tl["sous_titres"]}
    fichiers = {v["fichier"] for v in tl["voix"]}
    for v in tl["voix"]:
        if v["fichier"] not in voix_st:
            ecarts.append(f"**{v['plan']}** — la voix {v['fichier']} n'a pas de sous-titre → vérifier son texte")
    for e in tl["sous_titres"]:
        if e["voix"] not in fichiers:
            ecarts.append(f"**?** — sous-titre « {' '.join(e['mots'])} » sans voix")
    methodes = sorted({v.get("methode_synchro", "?") for v in tl["voix"]})
    secours = [f"**{v['plan']}** — {v.get('id', v['fichier'])} synchronisée par « {v.get('methode_synchro')} » "
               f"(whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, "
               f"ou régénérer la réplique dans Grok"
               for v in tl["voix"] if not v.get("methode_synchro", "").startswith("whisper")]
    verif(not secours, "Synchro au mot par alignement whisper (pas de secours)",
          f"{len(tl['voix']) - len(secours)}/{len(tl['voix'])} voix", secours)
    ecorchees = [f"**{v['plan']}** — 🔴 {v.get('id', v['fichier'])} : {pourcent(v['taux'])} des mots reconnus, "
                 f"non reconnus : {', '.join(v.get('non_reconnus') or [])} (« {v['texte']} ») → mot probablement "
                 f"écorché : régénérer dans Grok"
                 for v in tl["voix"] if v.get("taux") is not None and v["taux"] < TAUX_MIN]
    verif(not ecorchees, f"Voix Grok : au moins {pourcent(TAUX_MIN)} des mots reconnus par whisper",
          f"{len(tl['voix']) - len(ecorchees)}/{len(tl['voix'])} voix", ecorchees)
    verif(not ecarts, "Chaque voix a ses sous-titres (et inversement)",
          f"{len(tl['voix'])} voix, {len(tl['sous_titres'])} sous-titres ; synchro : {', '.join(methodes)}", ecarts)

    # 5 bis. règle bouche : une bouche visible ne dit pas plus de 1,5 s (le reste hors champ, L-cut)
    parole: dict[str, list[tuple[float, float]]] = {}
    for e in tl["sous_titres"]:
        parole.setdefault(e["voix"], []).append((e["debut"], e["fin"]))
    bouches = []
    for p in plans:
        if p["type"] not in ("gros_plan", "gros_plan_extreme"):
            continue
        for v in tl["voix"]:
            # locuteur à l'écran : listé dans « personnages », ou plan qui porte la voix s'il n'y a pas de liste
            visible = (v["locuteur"] in p["personnages"]) if p.get("personnages") else v["plan"] == p["id"]
            if not visible:
                continue
            dedans = sum(max(0.0, min(b, p["fin"]) - max(a, p["debut"]))
                         for a, b in parole.get(v["fichier"], [(v["debut"], v["fin"])]))
            if dedans > BOUCHE_MAX + 0.05:
                bouches.append(f"**{p['id']}** — {p['type']} de {v['locuteur']} : {dedans:.1f} s de "
                               f"{Path(v['fichier']).name} sur sa bouche → couper le plan à ~1,5 s et "
                               f"finir la réplique hors champ (réaction, insert ou plan de dos)")
    verif(not bouches, f"Règle bouche : pas plus de {BOUCHE_MAX} s de voix sur le gros plan du locuteur",
          f"{len(bouches)} plan(s)", bouches)

    # 6. mouvement dès la première seconde
    im = lire_images(final, 90, 160, gris=True, filtre="trim=0:1").astype(np.float32)
    mv = float(np.abs(np.diff(im, axis=0)).mean()) if len(im) > 1 else 0.0
    verif(mv >= SEUIL_MOUVEMENT_OUVERTURE, "Mouvement dès la première seconde",
          f"mouvement moyen {mv:.2f} (seuil {SEUIL_MOUVEMENT_OUVERTURE})",
          [] if mv >= SEUIL_MOUVEMENT_OUVERTURE else
          [f"**{plans[0]['id']}** — ouverture immobile → choisir un clip d'action ou forcer camera: push_in"])

    # 7. éléments manquants et banques
    verif(not tl["manquants"], "Tous les clips et voix présents", f"{len(tl['manquants'])} manquant(s)",
          [f"MANQUANT : {m}" for m in tl["manquants"]])

    planche(final, dossier / "export" / f"P{n}_planche.jpg", d)

    # Rapport
    L = [f"# Contrôle — {histoire} P{n}", "",
         f"Vidéo : `export/{final.name}` · {d:.1f} s · {len(plans)} plans · planche : `export/P{n}_planche.jpg`", "",
         f"**Résultat : {'OK' if not ko else f'{len(ko)} KO'}** ({len(ok)} OK)", ""]
    if tl.get("erreurs_grammaire"):
        L += ["## Erreurs de grammaire (montage forcé)", ""] + [f"- {e}" for e in tl["erreurs_grammaire"]] + [""]
    L += ["## Vérifications", "", "| | Contrôle | Mesure |", "|---|---|---|"]
    L += [f"| ❌ | {t} | {dt} |" for t, dt, _ in ko] + [f"| ✅ | {t} | {dt} |" for t, dt, _ in ok]
    if any(e for _, _, e in ko):
        L += ["", "## Écarts et corrections proposées", ""]
        for t, _, ec in ko:
            for e in ec:
                L.append(f"- {e}")
    if tl["voix"]:
        L += ["", "## Voix (son Grok) — mots reconnus par whisper", "",
              "| Voix | Plan | Source | Mots reconnus | Réplique |", "|---|---|---|---|---|"]
        for v in tl["voix"]:
            t = v.get("taux")
            manq = f" — non reconnus : {', '.join(v['non_reconnus'])}" if v.get("non_reconnus") else ""
            taux = "?" if t is None else (pourcent(t) + manq if t >= TAUX_MIN else
                                          f'<span style="color:red">🔴 **{pourcent(t)}** — à régénérer dans Grok{manq}</span>')
            L.append(f"| {v.get('id', Path(v['fichier']).stem)} | {v['plan']} | {v.get('source', '')} | {taux} | {v['texte']} |")
    if tl["banques_vides"]:
        L += ["", "## Sons", "", "Montage fait **sans** ces banques (vides) : "
              + ", ".join(f"`{b}`" for b in tl["banques_vides"]) + ".",
              "Dépose des fichiers dedans et relance le montage pour avoir musique et bruitages."]
    if tl["avertissements"]:
        L += ["", "## Avertissements", ""] + [f"- {a}" for a in tl["avertissements"]]
    L += ["", "## Plans", "", "| Plan | Type | Entrée | Début | Durée | in → out | Caméra | Voix |",
          "|---|---|---|---|---|---|---|---|"]
    for p in plans:
        dc = p["decision"]
        io = "MANQUANT" if dc["manquant"] else f"{dc['in']:.2f} → {dc['out']:.2f}"
        cam = ("push-in" if dc["push_in"] else "—") + (f" · ×{p['vitesse']}" if p["vitesse"] != 1 else "") \
            + (" · flashback" if p["flashback"] else "")
        L.append(f"| {p['id']} | {p['type']} | {p['transition_entree']} | {p['debut']:.2f} | {p['duree']:.2f} | "
                 f"{io} | {cam} | {p['nb_voix']} |")
    L += ["", "## Voix", "", "| Voix | Plan | Début | Fin | Synchro |", "|---|---|---|---|---|"]
    for v in tl["voix"]:
        L.append(f"| {v['fichier']} | {v['plan']} | {v['debut']:.2f} | {v['fin']:.2f} | {v['methode_synchro']} |")
    rapport = dossier / "export" / f"P{n}_rapport.md"
    rapport.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[P{n}] rapport → {rapport} ({'OK' if not ko else f'{len(ko)} KO'})")
    return 1 if ko else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage : controle_episode.py <histoire> P<n>")
    sys.exit(controler(sys.argv[1], sys.argv[2]))
