"""Lecture et validation de decoupage.json, calcul de la ligne de temps.

Le découpage est le contrat entre le créatif et le monteur. Ici, rien n'est
modifié dans l'histoire : on vérifie, on calcule les temps, on signale.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from commun import (CAMERAS, DUREE_MAX, DUREE_MAX_FINAL, DUREE_MIN, FPS, MOYENNE_MAX,
                    MOYENNE_MIN, OVERLAYS, TRANSITIONS, TYPES, mot_est_vert)


@dataclass
class Verdict:
    erreurs: list[str] = field(default_factory=list)       # bloquent le montage (sauf --forcer)
    avertissements: list[str] = field(default_factory=list)

    def err(self, plan: str, msg: str, correction: str = ""):
        self.erreurs.append(f"**{plan}** — {msg}" + (f" → {correction}" if correction else ""))

    def avert(self, plan: str, msg: str, correction: str = ""):
        self.avertissements.append(f"**{plan}** — {msg}" + (f" → {correction}" if correction else ""))


def charger(chemin: Path) -> dict:
    d = json.loads(chemin.read_text(encoding="utf-8"))
    for p in d["plans"]:
        p.setdefault("in", None)
        p.setdefault("out", None)
        p.setdefault("camera", "auto")
        p.setdefault("transition_entree", "coupe")
        p.setdefault("zoom_punch", None)
        p.setdefault("vitesse", 1.0)
        p.setdefault("flashback", False)
        p.setdefault("silence_avant", 0.0)
        p.setdefault("voix", [])
        p.setdefault("sfx", [])
        p.setdefault("overlay", None)
        for v in p["voix"]:
            v.setdefault("debut_dans_plan", None)
            v.setdefault("echo", False)
    d.setdefault("fin", {})
    d["fin"].setdefault("noir", 0.6)
    d["fin"].setdefault("carte", 1.2)
    d["fin"].setdefault("sfx", "boom")
    d.setdefault("musique", [])
    return d


def valider(d: dict, da: dict | None = None) -> Verdict:
    """da = direction artistique de la série (transitions autorisées, rythme visé)."""
    v = Verdict()
    autorisees = set(da["transitions"]["autorisees"]) if da else set(TRANSITIONS) - {"noir"}
    plans = d["plans"]
    if not plans:
        v.err("découpage", "aucun plan")
        return v
    ids = set()
    for i, p in enumerate(plans):
        pid = p.get("id", f"#{i + 1}")
        if pid in ids:
            v.err(pid, "id en double")
        ids.add(pid)
        dernier = i == len(plans) - 1
        if p.get("type") not in TYPES:
            v.err(pid, f"type inconnu « {p.get('type')} »", f"un de : {', '.join(sorted(TYPES))}")
        if p["transition_entree"] not in TRANSITIONS:
            v.err(pid, f"transition inconnue « {p['transition_entree']} »")
        elif p["transition_entree"] == "noir":
            v.err(pid, "transition « noir » interdite en cours d'épisode (le noir est réservé à la fin)",
                  "mettre « coupe », « eclair » ou « flash_blanc »")
        elif p["transition_entree"] not in autorisees | {"coupe"}:
            v.err(pid, f"transition « {p['transition_entree']} » exclue par la DA de la série",
                  f"une de : {', '.join(sorted(autorisees | {'coupe'}))}")
        if i == 0 and p["transition_entree"] != "coupe":
            v.err(pid, "le premier plan doit démarrer sur l'action (transition « coupe »)")
        if p["camera"] not in CAMERAS:
            v.err(pid, f"caméra inconnue « {p['camera']} »", "auto, push_in ou fixe")
        duree = p.get("duree")
        if duree is None:
            v.err(pid, "champ « duree » manquant")
        else:
            lim = DUREE_MAX_FINAL if dernier else DUREE_MAX
            if duree < DUREE_MIN:
                v.err(pid, f"plan de {duree} s, sous le minimum de {DUREE_MIN} s", "allonger le plan")
            if duree > lim:
                v.err(pid, f"plan de {duree} s, au-delà du maximum de {lim} s",
                      "couper en deux plans de types différents")
        if not (0.25 <= float(p["vitesse"]) <= 2.0):
            v.err(pid, f"vitesse {p['vitesse']} hors limites (0,25 à 2)")
        if i > 0 and p.get("type") == plans[i - 1].get("type"):
            v.err(pid, f"même type que le plan précédent ({p['type']})",
                  "changer le type de l'un des deux plans dans le découpage")
        zp = p["zoom_punch"]
        if zp is not None:
            if not (1.0 < float(zp.get("echelle", 0)) <= 3.0) or len(zp.get("centre", [])) != 2:
                v.err(pid, "zoom_punch invalide", '{"echelle": 1.6, "centre": [0.5, 0.35]}')
        ov = p["overlay"]
        if ov is not None and ov.get("modele") not in OVERLAYS:
            v.err(pid, f"overlay inconnu « {ov.get('modele')} »", f"un de : {', '.join(sorted(OVERLAYS))}")
        for k, voix in enumerate(p["voix"]):
            texte = voix.get("texte", "")
            if not texte.strip():
                v.err(pid, f"voix {k + 1} sans « texte » (nécessaire à la synchro des sous-titres)")
                continue
            verts = [m for m in texte.split() if mot_est_vert(m)]
            if len(verts) > 1:
                v.err(pid, f"voix {voix.get('fichier')} : {len(verts)} mots en majuscules ({', '.join(verts)})",
                      "un seul mot en MAJUSCULES par voix")
            elif not verts:
                v.avert(pid, f"voix {voix.get('fichier')} : aucun mot vert")
        if p.get("in") is not None and p.get("out") is not None and duree:
            attendu = p["in"] + duree * float(p["vitesse"])
            if abs(attendu - p["out"]) > 0.05:
                v.avert(pid, f"in/out ({p['in']}–{p['out']}) ne correspondent pas à duree × vitesse "
                             f"({duree} × {p['vitesse']}) : le out utilisé sera {attendu:.2f}")
    durees = [p.get("duree") or 0 for p in plans]
    moy = sum(durees) / len(durees)
    lo, hi = MOYENNE_MIN, MOYENNE_MAX
    if da:
        cible, tol = float(da["rythme"]["duree_moyenne"]), float(da["rythme"]["tolerance"])
        lo, hi = cible - tol, cible + tol
    if not (lo <= moy <= hi):
        v.avert("découpage", f"durée moyenne des plans {moy:.2f} s (visée {lo:.2f}–{hi:.2f} s)")
    return v


def ligne_de_temps(d: dict) -> list[dict]:
    """Début/fin de chaque plan sur l'axe final, calés sur des images entières (pas de dérive)."""
    t, res = 0.0, []
    for p in d["plans"]:
        f0 = round(t * FPS)
        t += p["duree"]
        f1 = round(t * FPS)
        res.append({"id": p["id"], "f0": f0, "f1": f1, "debut": f0 / FPS, "fin": f1 / FPS})
    return res
