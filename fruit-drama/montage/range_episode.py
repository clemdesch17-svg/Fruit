#!/usr/bin/env python3
"""Range le contenu de fruit-drama/inbox/ dans series/<histoire>/P<n>/.

    python3 montage/range_episode.py <histoire> P<n>                     # range l'inbox
    python3 montage/range_episode.py <histoire> P<n> --pour P3-05        # nouveaux clips = versions de P3-05
    python3 montage/range_episode.py <histoire> P<n> --decaler P3-12 [--de 1]   # décale les clips à partir de P3-12
    python3 montage/range_episode.py <histoire> P<n> --echanger P3-05 P3-06
    python3 montage/range_episode.py <histoire> P<n> --version P3-05 v2  # impose la version gardée
    python3 montage/range_episode.py <histoire> P<n> --placer "<clip brut>" P3-05   # ou un clip voix P3-V07
    python3 montage/range_episode.py <histoire> P<n> --voix <son_déposé> P3-V05

Toutes les voix viennent du son des clips Grok (pas d'ElevenLabs).

Règles :
- zips décompressés (dates d'origine conservées) ; le .json qui contient "plans" devient
  decoupage.json ;
- les clips sont rangés dans l'ORDRE DE GÉNÉRATION (date de modification, ou date dans le zip),
  qui est l'ordre de la liste des prompts (prompts.md) : chaque plan qui a son propre clip,
  suivi des clips voix de ses répliques hors champ. Le n-ième clip va au n-ième prompt encore
  sans clip ; s'il y a plus de clips que de prompts libres, les clips consécutifs dont la
  1re image se ressemble le plus sont des versions du même plan ;
- le son de chaque clip est transcrit (faster-whisper, gardé en cache) pour VÉRIFIER : réplique
  prévue reconnue (taux), ou réplique d'un autre prompt entendue → alerte « ordre décalé ? » ;
- version gardée = taux de mots reconnus de la réplique, puis mouvement + netteté ;
- voix.json : pour chaque réplique, sa source —
    · « clip » : le son du clip du plan, avec le début et la fin de la phrase dans le clip
      (synchro native, aucun fichier voix) ;
    · « voix » : voix/<id>.wav, son du clip voix coupé avant et après la phrase et
      légèrement débruité ;
  et le taux de mots reconnus (🔴 sous 85 % : mot probablement écorché, à régénérer dans Grok) ;
- sons déposés en audio (hors banques) : traités comme des clips voix ;
- sortie : export/P<n>_verif_clips.jpg (planche de vérification) et export/P<n>_rangement.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignement import pourcent  # noqa: E402
from commun import (MUSIQUE, POLICES, RACINE, SERIES, SFX, courbe_mouvement, duree_media,  # noqa: E402
                    lire_audio, lire_images, run)

INBOX = RACINE / "inbox"
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}
AUDIO = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".aac"}
SEUIL_VOIX = 0.80     # son déposé en audio : rattaché à une réplique à partir de ce taux
SEUIL_ID = 0.60       # un clip « contient » une réplique à partir de ce taux de mots reconnus
SEUIL_TAUX = 0.85     # sous ce taux : mot probablement écorché → à régénérer dans Grok
BANQUES = {d.name: d for d in list(SFX.iterdir()) + list(MUSIQUE.iterdir()) if d.is_dir()} \
    if SFX.exists() and MUSIQUE.exists() else {}


def horodatage(t: float) -> str:
    return dt.datetime.fromtimestamp(t).strftime("%d/%m %H:%M:%S")


class Rangeur:
    def __init__(self, histoire: str, partie: str):
        self.n = int(partie.upper().lstrip("P"))
        self.histoire = histoire
        self.dossier = SERIES / histoire / f"P{self.n}"
        for d in ("clips", "voix", "bruts", "voix_brutes", "export"):
            (self.dossier / d).mkdir(parents=True, exist_ok=True)
        self.etat_f = self.dossier / "rangement.json"
        self.etat = json.loads(self.etat_f.read_text(encoding="utf-8")) if self.etat_f.exists() \
            else {"clips": {}, "voix": {}, "journal": []}
        self.notes: list[str] = []

    # ------------------------------------------------------------ inbox
    def vider_inbox(self, pour: str | None = None):
        INBOX.mkdir(exist_ok=True)
        traite = INBOX / "_traite" / dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        for z in sorted(INBOX.rglob("*.zip")):
            if "_traite" in z.parts:
                continue
            cible = INBOX / f"_zip_{z.stem}"
            with zipfile.ZipFile(z) as zf:
                for info in zf.infolist():
                    nom = Path(info.filename)
                    if info.is_dir() or "__MACOSX" in nom.parts or nom.name.startswith("."):
                        continue
                    f = cible / nom
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_bytes(zf.read(info))
                    t = dt.datetime(*info.date_time).timestamp()       # date d'origine dans le zip
                    os.utime(f, (t, t))
            self._archiver(z, traite)
            self.notes.append(f"zip décompressé : {z.name}")

        fichiers = [f for f in INBOX.rglob("*") if f.is_file() and "_traite" not in f.parts
                    and not f.name.startswith(".")]
        decoupages, clips, audios, sons = [], [], [], []
        for f in fichiers:
            ext = f.suffix.lower()
            if ext == ".json":
                try:
                    d = json.loads(f.read_text(encoding="utf-8"))
                    if isinstance(d, dict) and "plans" in d:
                        decoupages.append((f, d))
                        continue
                except (UnicodeDecodeError, json.JSONDecodeError):
                    pass
            elif ext in VIDEO:
                clips.append(f)
                continue
            elif ext in AUDIO:
                banque = next((p for p in f.parents if p.name in BANQUES), None)
                (sons if banque else audios).append((f, banque))
                continue
            self.notes.append(f"ignoré (type inconnu) : {f.relative_to(INBOX)}")

        self._ranger_decoupage(decoupages, traite)
        for f, banque in sons:
            dest = BANQUES[banque.name] / f.name
            shutil.move(str(f), dest)
            self.notes.append(f"son ajouté à la banque {banque.name} : {f.name}")
        nouveaux = []
        for f in clips:
            t = f.stat().st_mtime
            dest = self._unique(self.dossier / "bruts" / f.name)
            shutil.move(str(f), dest)
            os.utime(dest, (t, t))
            nouveaux.append(dest.name)
            self.etat["clips"][dest.name] = {"date": t, "plan": None, "version": None}
        for f, _ in audios:
            dest = self._unique(self.dossier / "voix_brutes" / f.name)
            shutil.move(str(f), dest)
            self.etat["voix"][dest.name] = {"statut": "nouveau"}
        for d in INBOX.glob("_zip_*"):
            shutil.rmtree(d, ignore_errors=True)
        return nouveaux, pour

    def _archiver(self, f: Path, traite: Path):
        traite.mkdir(parents=True, exist_ok=True)
        shutil.move(str(f), self._unique(traite / f.name))

    @staticmethod
    def _unique(p: Path) -> Path:
        k, q = 2, p
        while q.exists():
            q = p.with_name(f"{p.stem}_{k}{p.suffix}")
            k += 1
        return q

    def _ranger_decoupage(self, decoupages, traite):
        if not decoupages:
            return
        bons = [x for x in decoupages if int(x[1].get("partie", self.n)) == self.n] or decoupages
        f, d = bons[0]
        dest = self.dossier / "decoupage.json"
        if dest.exists() and json.loads(dest.read_text(encoding="utf-8")) != d:
            shutil.copy2(dest, self.dossier / f"decoupage.ancien.{dt.datetime.now():%Y%m%d-%H%M%S}.json")
            self.notes.append("ancien decoupage.json gardé en copie")
        dest.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        self.notes.append(f"découpage rangé : {f.name} → decoupage.json ({len(d['plans'])} plans)")
        for g, _ in decoupages:
            self._archiver(g, traite)
        if len(decoupages) > 1:
            self.notes.append(f"⚠ {len(decoupages)} découpages déposés : gardé {f.name}")

    # ------------------------------------------------------------ clips
    def plans(self) -> list[dict]:
        f = self.dossier / "decoupage.json"
        if not f.exists():
            raise SystemExit("Pas de decoupage.json : dépose-le dans fruit-drama/inbox/ puis relance.")
        return json.loads(f.read_text(encoding="utf-8"))["plans"]

    @staticmethod
    def reutilise(p: dict) -> str | None:
        """None si le plan attend son propre clip ; sinon ce qu'il réutilise (id d'un autre plan
        de la partie — règle « un clip, plusieurs plans » — ou chemin d'un clip de flashback)."""
        clip = p.get("clip")
        if not clip:
            return None
        c = Path(clip)
        if c.parent.name == "clips" and len(c.parts) == 2:
            return None if c.stem == p["id"] else c.stem
        return clip

    def a_tourner(self) -> list[str]:
        return [p["id"] for p in self.plans() if not self.reutilise(p)]

    # ------------------------------------------------------------ répliques
    def repliques(self) -> list[dict]:
        """Répliques du découpage : id, texte, locuteur, plan, porteur (plan dont le clip montre
        le locuteur) et hors_champ (champ explicite, sinon locuteur absent des personnages)."""
        plans = self.plans()
        ids = {p["id"] for p in plans}
        res = []
        for p in plans:
            src = self.reutilise(p)
            porteur = p["id"] if not src else (src if src in ids else None)   # None = flashback
            for v in p.get("voix", []):
                hc = v.get("hors_champ")
                if hc is None:
                    persos = p.get("personnages")
                    hc = bool(persos) and v.get("locuteur") not in persos
                res.append({"id": v.get("id") or Path(v["fichier"]).stem, "texte": v["texte"],
                            "locuteur": v.get("locuteur", ""), "plan": p["id"], "porteur": porteur,
                            "hors_champ": bool(hc) or porteur is None})
        return res

    def ecouter(self, f: Path, etat: dict) -> list:
        """Mots entendus dans le son d'un clip ou d'une voix (transcription gardée dans l'état)."""
        if "entendu" not in etat:
            from alignement import transcrire
            try:
                sig = lire_audio(f, 16000)
            except Exception:      # clip sans piste son
                sig = np.zeros(0, np.float32)
            rec = transcrire(sig) if len(sig) > 1600 else []
            etat["entendu"] = [[m, round(a, 2), round(b, 2)] for m, a, b in rec]
        return etat["entendu"]

    @staticmethod
    def trouver(entendu: list, texte: str) -> tuple[float, float | None, float | None, list[str]]:
        """(taux de mots reconnus, début, fin de la phrase dans le son, mots non reconnus)."""
        from alignement import _parts, apparier, mots_du_texte
        # re-normalisés à chaque fois : la transcription en cache reste valable si la normalisation change
        reconnus = [(p, a, b) for m, a, b in entendu for p in _parts(m)]
        temps, taux, _, manquants = apparier(mots_du_texte(texte), reconnus)
        t = [x for x in temps if x]
        return taux, (t[0][0] if t else None), (t[-1][1] if t else None), manquants

    def meilleure_replique(self, entendu: list, repliques: list[dict]):
        best = (0.0, None)
        for r in repliques:
            taux = self.trouver(entendu, r["texte"])[0]
            if taux > best[0]:
                best = (taux, r)
        return best

    def ordre_prompts(self) -> list[tuple[str, str]]:
        """La liste des prompts dans l'ordre où l'utilisateur génère les clips (= prompts.md) :
        chaque plan qui a son propre clip, suivi des clips voix de ses répliques hors champ."""
        hc = {r["id"]: r["hors_champ"] for r in self.repliques()}
        res = []
        for p in self.plans():
            if not self.reutilise(p):
                res.append(("plan", p["id"]))
            for v in p.get("voix", []):
                vid = v.get("id") or Path(v["fichier"]).stem
                if hc.get(vid) and Path(str(p.get("clip", ""))).parent.name in ("clips", ""):
                    res.append(("voix", vid))
        return res

    def verifier_ordre(self, nom: str, attendu: tuple[str, str]):
        """Whisper ne range plus rien : il vérifie que le clip contient bien la réplique prévue."""
        c = self.etat["clips"][nom]
        reps = self.repliques()
        prevues = [r for r in reps if (attendu[0] == "voix" and r["id"] == attendu[1])
                   or (attendu[0] == "plan" and not r["hors_champ"] and r["porteur"] == attendu[1])]
        taux, r = self.meilleure_replique(self.ecouter(self.dossier / "bruts" / nom, c), reps)
        if prevues:
            t = max(self.trouver(c["entendu"], x["texte"])[0] for x in prevues)
            c.update(replique=prevues[0]["id"], taux=round(t, 3))
        if r is not None and taux >= SEUIL_ID and r not in prevues:
            ou = r["id"] if r["hors_champ"] else r["porteur"]
            self.notes.append(f"⚠ {nom} rangé sur {attendu[1]} mais on y entend {r['id']} "
                              f"(« {r['texte'][:40]}… », prévu sur {ou}) : ordre de génération décalé ? "
                              f"→ --decaler / --echanger / --placer")
        elif prevues and c.get("taux", 0) < SEUIL_ID:
            self.notes.append(f"⚠ {nom} rangé sur {attendu[1]} : la réplique {prevues[0]['id']} n'y est pas "
                              f"reconnue ({pourcent(c.get('taux', 0))})")

    def _signature(self, nom: str) -> np.ndarray:
        im = lire_images(self.dossier / "bruts" / nom, 48, 85, gris=True, filtre="trim=0:0.2")
        return im[0].astype(np.float32) if len(im) else np.zeros((85, 48), np.float32)

    def attribuer(self, nouveaux: list[str], pour: str | None):
        ids = self.a_tourner()
        nouveaux = sorted(nouveaux, key=lambda n: (self.etat["clips"][n]["date"], n))
        if not nouveaux:
            return
        for n in nouveaux:                       # transcription de chaque clip (gardée en cache)
            self.ecouter(self.dossier / "bruts" / n, self.etat["clips"][n])
        if pour:
            if pour not in ids:
                raise SystemExit(f"Plan inconnu : {pour}")
            for c in nouveaux:
                self._ajouter_version(c, pour)
            self.notes.append(f"{len(nouveaux)} clip(s) ajouté(s) comme versions de {pour}")
            return
        # rangement = ordre de génération : le n-ième clip est le n-ième prompt encore sans clip
        occ_p = {c["plan"] for c in self.etat["clips"].values() if c["plan"]}
        occ_v = {c.get("clip_voix") for c in self.etat["clips"].values() if c.get("clip_voix")}
        libres = [it for it in self.ordre_prompts()
                  if it[1] not in (occ_p if it[0] == "plan" else occ_v)]
        # groupes de versions : les clips consécutifs à la 1re image la plus proche
        groupes = [[c] for c in nouveaux]
        extra = len(nouveaux) - len(libres)
        if extra > 0 and len(nouveaux) > 1:
            sig = [self._signature(c) for c in nouveaux]
            dist = [float(np.abs(sig[k] - sig[k + 1]).mean()) for k in range(len(nouveaux) - 1)]
            for k in sorted(range(len(dist)), key=lambda k: dist[k])[:extra]:
                self.etat["clips"][nouveaux[k + 1]]["_avec_precedent"] = round(dist[k], 1)
            groupes = []
            for k, c in enumerate(nouveaux):
                if k and "_avec_precedent" in self.etat["clips"][c]:
                    groupes[-1].append(c)
                else:
                    groupes.append([c])
            for c in nouveaux:
                self.etat["clips"][c].pop("_avec_precedent", None)
        for it, groupe in zip(libres, groupes):
            for c in groupe:
                if it[0] == "plan":
                    self._ajouter_version(c, it[1])
                else:
                    self.etat["clips"][c].update(clip_voix=it[1], plan=None)
                self.verifier_ordre(c, it)
            if it[0] == "voix":
                self.notes.append(f"{', '.join(groupe)} : clip voix de {it[1]} (son seul)")
        for groupe in groupes[len(libres):]:
            for c in groupe:
                self.notes.append(f"⚠ clip non attribué (plus de clips que de prompts) : {c}")

    def _ajouter_version(self, clip: str, plan: str):
        deja = [c["version"] for c in self.etat["clips"].values() if c["plan"] == plan and c["version"]]
        self.etat["clips"][clip].update(plan=plan, version=max(deja, default=0) + 1)
        self.etat["clips"][clip].pop("choisi", None)

    def qualite(self, nom: str) -> dict:
        c = self.etat["clips"][nom]
        if "mouvement" not in c:
            f = self.dossier / "bruts" / nom
            d = duree_media(f)
            courbe, _ = courbe_mouvement(f)
            im = lire_images(f, 360, 640, gris=True, filtre=f"trim={d / 2:.2f}:{d / 2 + 0.1:.2f}")
            a = im[0].astype(np.float32)[120:520, 60:300] if len(im) else np.zeros((10, 10), np.float32)
            lap = a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:]
            c.update(duree=round(d, 2), mouvement=round(float(courbe[3:-3].mean() if len(courbe) > 8 else courbe.mean()), 2),
                     nettete=round(float(lap.var()), 1))
        return c

    def choisir_versions(self):
        a_lecran: dict[str, list[dict]] = {}
        for r in self.repliques():
            if not r["hors_champ"]:
                a_lecran.setdefault(r["porteur"], []).append(r)
        par_plan: dict[str, list[str]] = {}
        for nom, c in self.etat["clips"].items():
            if c["plan"]:
                par_plan.setdefault(c["plan"], []).append(nom)
        for plan, noms in par_plan.items():
            if len(noms) < 2:
                self.etat["clips"][noms[0]]["choisi"] = True
                continue
            if any(self.etat["clips"][n].get("impose") for n in noms):
                continue
            q = {n: self.qualite(n) for n in noms}
            mm = max(x["mouvement"] for x in q.values()) or 1
            nm = max(x["nettete"] for x in q.values()) or 1
            # la réplique bien dite d'abord (taux × 3), puis mouvement + netteté
            reps = a_lecran.get(plan, [])
            taux = {n: (sum(self.trouver(self.ecouter(self.dossier / "bruts" / n, self.etat["clips"][n]),
                                         r["texte"])[0] for r in reps) / len(reps)) if reps else None
                    for n in noms}
            score = {n: q[n]["mouvement"] / mm + q[n]["nettete"] / nm + 3 * (taux[n] or 0) for n in noms}
            best = max(noms, key=lambda n: score[n])
            for n in noms:
                self.etat["clips"][n]["choisi"] = n == best

            def desc(n):
                t = f"mots reconnus {pourcent(taux[n])}, " if taux[n] is not None else ""
                return f"v{self.etat['clips'][n]['version']} ({t}mouvement {q[n]['mouvement']}, netteté {q[n]['nettete']})"
            self.notes.append(f"{plan} : {len(noms)} versions → {desc(best)} gardée contre "
                              + ", ".join(desc(n) for n in noms if n != best))

    def materialiser(self):
        """Reconstruit clips/ depuis l'état : <id>.mp4 = version gardée, <id>_vK.mp4 = chaque version."""
        clips = self.dossier / "clips"
        par_plan0: dict[str, list[dict]] = {}
        for c in self.etat["clips"].values():               # versions renumérotées 1..k par plan
            if c["plan"]:
                par_plan0.setdefault(c["plan"], []).append(c)
        for cs in par_plan0.values():
            for k, c in enumerate(sorted(cs, key=lambda c: (c["version"] or 99, c["date"])), 1):
                c["version"] = k
            if not any(c.get("choisi") for c in cs):
                max(cs, key=lambda c: c["date"])["choisi"] = True
        for f in self.etat.get("_fichiers_generes", []):
            (clips / f).unlink(missing_ok=True)
        generes = []
        plans = {p["id"]: p for p in self.plans()}
        par_plan: dict[str, list[str]] = {}
        for nom, c in self.etat["clips"].items():
            if c["plan"]:
                par_plan.setdefault(c["plan"], []).append(nom)
        for plan, noms in par_plan.items():
            cible = Path(plans[plan].get("clip") or f"clips/{plan}.mp4").name
            noms.sort(key=lambda n: self.etat["clips"][n]["version"])
            for n in noms:
                src = self.dossier / "bruts" / n
                if len(noms) > 1:
                    v = clips / f"{Path(cible).stem}_v{self.etat['clips'][n]['version']}{src.suffix}"
                    _lier(src, v)
                    generes.append(v.name)
                if self.etat["clips"][n].get("choisi"):
                    _lier(src, clips / cible)
                    generes.append(cible)
        self.etat["_fichiers_generes"] = generes

    # ------------------------------------------------------- ajustements
    @staticmethod
    def _poste(c: dict) -> str | None:
        return c["plan"] or c.get("clip_voix")

    def _poser(self, nom: str, poste: str | None):
        """Met un clip sur un poste de la liste des prompts (plan ou clip voix), ou nulle part."""
        c = self.etat["clips"][nom]
        voix = {i for t, i in self.ordre_prompts() if t == "voix"}
        c.pop("clip_voix", None)
        c.update(plan=None, version=None)
        if poste in voix:
            c["clip_voix"] = poste
        elif poste:
            self._ajouter_version(nom, poste)

    def decaler(self, depuis: str, de: int):
        postes = [i for _, i in self.ordre_prompts()]
        if depuis not in postes:
            raise SystemExit(f"{depuis} n'est pas dans la liste des prompts (plan qui réutilise un clip ?)")
        k0 = postes.index(depuis)
        a_bouger = [(n, postes.index(self._poste(c))) for n, c in self.etat["clips"].items()
                    if self._poste(c) in postes and postes.index(self._poste(c)) >= k0]
        for n, k in sorted(a_bouger, key=lambda x: x[1], reverse=de > 0):
            k += de
            self._poser(n, postes[k] if 0 <= k < len(postes) else None)
        self.notes.append(f"clips décalés de {de:+d} à partir de {depuis} (dans l'ordre des prompts)")

    def placer(self, brut: str, poste: str):
        if brut not in self.etat["clips"]:
            raise SystemExit(f"Clip inconnu : {brut} (voir bruts/)")
        if poste not in [i for _, i in self.ordre_prompts()]:
            raise SystemExit(f"Poste inconnu ou plan qui réutilise le clip d'un autre plan : {poste}")
        self._poser(brut, poste)
        self.notes.append(f"{brut} placé sur {poste}")

    def echanger(self, a: str, b: str):
        for n, c in list(self.etat["clips"].items()):
            p = self._poste(c)
            if p in (a, b):
                self._poser(n, b if p == a else a)
        self.notes.append(f"clips de {a} et {b} échangés")

    def imposer_version(self, plan: str, version: str):
        v = int(version.lower().lstrip("v"))
        trouve = False
        for c in self.etat["clips"].values():
            if c["plan"] == plan:
                c["choisi"] = c["version"] == v
                c["impose"] = True
                trouve |= c["choisi"]
        if not trouve:
            raise SystemExit(f"{plan} n'a pas de version v{v}")
        self.notes.append(f"{plan} : v{v} imposée")

    # -------------------------------------------------------------- voix
    def identifier_voix(self):
        """Sons déposés en audio (hors banques) : rattachés à une réplique, comme des clips voix."""
        a_faire = [n for n, v in self.etat["voix"].items() if v.get("statut") == "nouveau"]
        reps = self.repliques()
        for n in a_faire:
            v = self.etat["voix"][n]
            taux, r = self.meilleure_replique(self.ecouter(self.dossier / "voix_brutes" / n, v), reps)
            v.update(cible=r["id"] if r else None, score=round(taux, 3),
                     statut="ok" if r and taux >= SEUIL_VOIX else "a_confirmer")

    def forcer_voix(self, brut: str, cible: str):
        if brut not in self.etat["voix"]:
            raise SystemExit(f"Voix brute inconnue : {brut} (voir voix_brutes/)")
        cible = Path(cible).stem
        if cible not in {r["id"] for r in self.repliques()}:
            raise SystemExit(f"Réplique inconnue : {cible}")
        self.etat["voix"][brut].update(statut="ok", cible=cible, impose=True)
        self.notes.append(f"voix {brut} → {cible} (confirmée à la main)")

    def _phrase(self, f: Path, etat: dict, texte: str):
        """(taux, début, fin) de la phrase dans un son, bornes rognées sur le son réellement actif."""
        from alignement import _recaler
        taux, a, b, manquants = self.trouver(self.ecouter(f, etat), texte)
        if a is None:
            return taux, None, None, manquants
        (a, b), = _recaler([(a, b)], lire_audio(f, 16000), 16000)
        return taux, round(a, 3), round(b, 3), manquants

    def _extraire(self, src: Path, a: float, b: float, rid: str) -> str:
        """Son d'un clip voix : coupé avant et après la phrase, passe-haut et débruitage léger."""
        a2, b2 = max(0.0, a - 0.12), min(duree_media(src), b + 0.25)
        d = b2 - a2
        dest = self.dossier / "voix" / f"{rid}.wav"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a2:.3f}", "-t", f"{d:.3f}", "-i", str(src), "-vn",
             "-af", f"highpass=f=70,afftdn=nr=10:nf=-45,afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.06):.3f}:d=0.06",
             "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(dest)])
        return str(dest.relative_to(self.dossier))

    def sources_voix(self) -> dict:
        """voix.json : d'où vient chaque réplique (son du clip du plan, ou clip voix nettoyé)."""
        plans = {p["id"]: p for p in self.plans()}
        choisis = {c["plan"]: n for n, c in self.etat["clips"].items() if c["plan"] and c.get("choisi")}
        bruts = self.dossier / "bruts"
        sources = {}
        for r in self.repliques():
            src = None
            porteur = r["porteur"]
            if not r["hors_champ"] and porteur in choisis:          # 1. dans le clip du plan
                n = choisis[porteur]
                taux, a, b, manq = self._phrase(bruts / n, self.etat["clips"][n], r["texte"])
                if taux >= SEUIL_ID:
                    src = {"source": "clip", "clip": plans[porteur].get("clip") or f"clips/{porteur}.mp4",
                           "debut": a, "fin": b, "taux": round(taux, 3), "non_reconnus": manq, "origine": n}
            if src is None:                                          # 2. clip voix ou son déposé
                cands = [(c.get("taux", 0), bruts / n, c) for n, c in self.etat["clips"].items()
                         if c.get("clip_voix") == r["id"]]
                cands += [(v.get("score", 0), self.dossier / "voix_brutes" / n, v)
                          for n, v in self.etat["voix"].items() if v.get("statut") == "ok" and v.get("cible") == r["id"]]
                if not cands:                                        # 3. réplique dite dans le clip d'un autre plan
                    for plan, n in choisis.items():
                        if plan != porteur:
                            t = self.trouver(self.ecouter(bruts / n, self.etat["clips"][n]), r["texte"])[0]
                            if t >= SEUIL_ID:
                                cands.append((t, bruts / n, self.etat["clips"][n]))
                if cands:
                    _, f, etat = max(cands, key=lambda x: x[0])
                    taux, a, b, manq = self._phrase(f, etat, r["texte"])
                    if a is not None:
                        src = {"source": "voix", "fichier": self._extraire(f, a, b, r["id"]),
                               "taux": round(taux, 3), "non_reconnus": manq, "origine": f.name}
                        if r["hors_champ"] is False:
                            src["note"] = f"réplique à l'écran introuvable dans le clip de {porteur} : posée hors champ"
            if src:
                src.update(plan=r["plan"], locuteur=r["locuteur"])
                sources[r["id"]] = src
        (self.dossier / "voix.json").write_text(json.dumps(sources, ensure_ascii=False, indent=1), encoding="utf-8")
        self.sources = sources
        return sources

    # ------------------------------------------------------------ bilan
    def planche(self) -> Path:
        plans = self.plans()
        par_plan: dict[str, list[tuple[str, dict]]] = {}
        for nom, c in self.etat["clips"].items():
            if c["plan"]:
                par_plan.setdefault(c["plan"], []).append((nom, c))
        cw, ih, th = 300, 533, 170
        sources = getattr(self, "sources", {})

        def voix_txt(p):
            ids = [v.get("id") or Path(v["fichier"]).stem for v in p.get("voix", [])]
            if not ids:
                return " · sans voix"
            if any(i not in sources for i in ids):
                return " · VOIX MANQUANTE"
            t = min(sources[i]["taux"] for i in ids)
            return f" · voix {pourcent(t)}" + (" À REFAIRE" if t < SEUIL_TAUX else "")
        cellules = []
        for p in plans:
            versions = sorted(par_plan.get(p["id"], []), key=lambda x: x[1]["version"])
            persos = p.get("personnages") or sorted({v.get("locuteur", "") for v in p.get("voix", [])} - {""})
            desc = f"{p.get('type', '?')} · {', '.join(persos) if persos else '—'}"
            src_autre = self.reutilise(p)
            if src_autre:
                f = self.dossier / p["clip"]          # / d'un chemin absolu = le chemin absolu
                im = lire_images(f, cw, ih, filtre="trim=0:0.1") if f.is_file() else []
                quoi = "flashback" if p.get("flashback") else "même clip"
                cellules.append((p["id"], desc, p.get("description", ""), im[0] if len(im) else None,
                                 f"{quoi} que {src_autre[:26]}" + ("" if f.is_file() else " (PAS ENCORE LÀ)") + "\n"
                                 + voix_txt(p).strip(" ·"), False))
                continue
            if not versions:
                cellules.append((p["id"], desc, p.get("description", ""), None, "PAS DE CLIP" + voix_txt(p), False))
            for nom, c in versions:
                f = self.dossier / "bruts" / nom
                d = duree_media(f)
                im = lire_images(f, cw, ih, filtre=f"trim={d / 2:.2f}:{d / 2 + 0.1:.2f}")
                vlab = f" v{c['version']}" + (" GARDÉE" if c.get("choisi") else "") if len(versions) > 1 else ""
                cellules.append((p["id"] + vlab, desc, p.get("description", ""),
                                 im[0] if len(im) else None, f"{nom[:34]}\n{horodatage(c['date'])}{voix_txt(p)}",
                                 bool(c.get("choisi")) and len(versions) > 1))
        for nom, c in self.etat["clips"].items():
            if c["plan"]:
                continue
            f = self.dossier / "bruts" / nom
            im = lire_images(f, cw, ih, filtre="trim=0:0.1")
            if c.get("clip_voix"):
                cellules.append((f"VOIX {c['clip_voix']}", "clip voix (son seul)", "", im[0] if len(im) else None,
                                 f"{nom[:34]}\n{horodatage(c['date'])} · {pourcent(c.get('taux', 0))}", False))
            else:
                cellules.append(("NON ATTRIBUÉ", "", "", im[0] if len(im) else None,
                                 f"{nom[:34]}\n{horodatage(c['date'])}", False))
        cols = min(5, max(1, len(cellules)))
        lignes = -(-len(cellules) // cols)
        W, Hc = cols * (cw + 12) + 12, ih + th + 12
        img = Image.new("RGB", (W, 90 + lignes * Hc), (18, 18, 18))
        dr = ImageDraw.Draw(img)
        f_titre = ImageFont.truetype(str(POLICES / "Anton-Regular.ttf"), 44)
        f_id = ImageFont.truetype(str(POLICES / "Anton-Regular.ttf"), 32)
        f_txt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
        dr.text((16, 18), f"{self.histoire} P{self.n} — vérification des clips", font=f_titre, fill="white")
        for k, (titre, desc, detail, im, src, choisi) in enumerate(cellules):
            x, y = 12 + (k % cols) * (cw + 12), 90 + (k // cols) * Hc
            if im is not None:
                img.paste(Image.fromarray(im), (x, y))
            else:
                dr.rectangle([x, y, x + cw, y + ih], fill=(90, 90, 90))
                dr.text((x + 60, y + ih // 2 - 20), "PAS DE CLIP", font=f_id, fill="white")
            if choisi:
                dr.rectangle([x - 3, y - 3, x + cw + 3, y + ih + 3], outline=(57, 255, 20), width=5)
            couleur = (255, 120, 120) if titre.startswith("NON") or src.startswith("PAS DE CLIP") else "white"
            dr.text((x, y + ih + 6), titre, font=f_id, fill=couleur)
            dr.text((x, y + ih + 50), desc[:34], font=f_txt, fill=(200, 200, 200))
            if detail:
                dr.text((x, y + ih + 72), detail[:34], font=f_txt, fill=(170, 170, 170))
            for j, ligne in enumerate(src.split("\n")):
                rouge = "MANQUANTE" in ligne or "PAS DE CLIP" in ligne or "À REFAIRE" in ligne
                dr.text((x, y + ih + 96 + 22 * j), ligne, font=f_txt, fill=(255, 120, 120) if rouge else (140, 140, 140))
        sortie = self.dossier / "export" / f"P{self.n}_verif_clips.jpg"
        img.save(sortie, quality=88)
        return sortie

    def bilan(self) -> tuple[Path, bool]:
        plans = self.plans()
        avec = {c["plan"] for c in self.etat["clips"].values() if c["plan"]}
        sans_clip = [p["id"] for p in plans if not self.reutilise(p) and p["id"] not in avec]
        for p in plans:   # plans qui réutilisent un clip : la source doit exister (flashback)
            src = self.reutilise(p)
            if src and src not in {q["id"] for q in plans}:
                if not (self.dossier / p["clip"]).is_file():
                    sans_clip.append(f"{p['id']} (flashback introuvable : {p['clip']})")
        reps = self.repliques()
        sources = getattr(self, "sources", {})
        voix_manq = [f"{r['id']} ({r['plan']}, {'hors champ' if r['hors_champ'] else 'à l’écran'}) "
                     f"« {r['texte']} »" for r in reps if r["id"] not in sources]
        a_conf = [(n, v) for n, v in self.etat["voix"].items() if v.get("statut") == "a_confirmer"]
        orphelins = [n for n, c in self.etat["clips"].items() if not c["plan"] and not c.get("clip_voix")]
        vides = [str(d.relative_to(RACINE)) for d in BANQUES.values()
                 if not any(f.suffix.lower() in AUDIO for f in d.iterdir())]
        complet = not (sans_clip or voix_manq or a_conf)
        L = [f"# Rangement — {self.histoire} P{self.n}", "",
             f"**{'COMPLET : prêt pour /monte' if complet else 'INCOMPLET'}** · {len(plans)} plans · "
             f"planche : `export/P{self.n}_verif_clips.jpg`", ""]
        if self.notes:
            L += ["## Ce qui a été fait", ""] + [f"- {x}" for x in self.notes] + [""]
        L += ["## Clips", "", "| Plan | Type | Fichier d'origine | Date | Version |", "|---|---|---|---|---|"]
        par_plan = {}
        for n, c in self.etat["clips"].items():
            par_plan.setdefault(c["plan"], []).append((n, c))
        for p in plans:
            for n, c in sorted(par_plan.get(p["id"], []), key=lambda x: x[1]["version"]):
                tag = f"v{c['version']}" + (" ★ gardée" if c.get("choisi") and len(par_plan[p['id']]) > 1 else "")
                L.append(f"| {p['id']} | {p.get('type', '')} | {n} | {horodatage(c['date'])} | {tag} |")
            if self.reutilise(p):
                L.append(f"| {p['id']} | {p.get('type', '')} | réutilise {self.reutilise(p)} | | |")
            elif p["id"] not in par_plan:
                L.append(f"| {p['id']} | {p.get('type', '')} | **MANQUANT** | | |")
        L += ["", "## Voix (son Grok)", "",
              f"Taux = mots de la réplique reconnus à l'identique par whisper. "
              f"🔴 sous {pourcent(SEUIL_TAUX)} : mot probablement écorché → régénérer le clip dans Grok.", "",
              "| Voix | Plan | Source | Mots reconnus | Réplique |", "|---|---|---|---|---|"]
        for r in reps:
            src = sources.get(r["id"])
            if src is None:
                L.append(f"| {r['id']} | {r['plan']} | **MANQUANTE** | | {r['texte']} |")
                continue
            quoi = (f"son du clip de {r['porteur']} ({src['debut']:.2f}–{src['fin']:.2f} s)" if src["source"] == "clip"
                    else f"clip voix `{src['origine']}` → `{src['fichier']}`")
            if src.get("note"):
                quoi += f" ⚠ {src['note']}"
            t = src["taux"]
            manq = f" — non reconnus : {', '.join(src['non_reconnus'])}" if src.get("non_reconnus") else ""
            taux = (pourcent(t) + manq if t >= SEUIL_TAUX else
                    f'<span style="color:red">🔴 **{pourcent(t)}** à régénérer{manq}</span>')
            L.append(f"| {r['id']} | {r['plan']} | {quoi} | {taux} | {r['texte']} |")
        L += ["", "## Ce qui manque", ""]
        L += [f"- clip : {x}" for x in sans_clip] + [f"- voix : {x}" for x in voix_manq]
        L += [f"- son déposé à confirmer : {n} (meilleure réplique : {v.get('cible')}, {pourcent(v.get('score', 0))})" for n, v in a_conf]
        L += [f"- 🔴 voix à régénérer dans Grok (mot écorché ?) : {i} ({pourcent(s['taux'])}, "
              f"non reconnus : {', '.join(s.get('non_reconnus', []))})"
              for i, s in sources.items() if s["taux"] < SEUIL_TAUX]
        L += [f"- clip non attribué : {x}" for x in orphelins]
        L += [f"- banque de sons vide : {x}" for x in vides]
        if L[-1] == "":
            L.append("- rien")
        rapport = self.dossier / "export" / f"P{self.n}_rangement.md"
        rapport.write_text("\n".join(L) + "\n", encoding="utf-8")
        return rapport, complet

    def sauver(self):
        self.etat["journal"].append({"date": dt.datetime.now().isoformat(timespec="seconds"), "notes": self.notes})
        self.etat_f.write_text(json.dumps(self.etat, ensure_ascii=False, indent=1), encoding="utf-8")


def _lier(src: Path, dest: Path):
    dest.unlink(missing_ok=True)
    try:
        os.link(src, dest)
    except OSError:
        shutil.copy2(src, dest)


def main():
    ap = argparse.ArgumentParser(description="Range l'inbox dans series/<histoire>/P<n>/")
    ap.add_argument("histoire")
    ap.add_argument("partie")
    ap.add_argument("--pour", help="les nouveaux clips sont des versions de ce plan")
    ap.add_argument("--decaler", metavar="PLAN")
    ap.add_argument("--de", type=int, default=1, help="décalage (+1 = vers les plans suivants)")
    ap.add_argument("--echanger", nargs=2, metavar=("PLAN_A", "PLAN_B"))
    ap.add_argument("--version", nargs=2, metavar=("PLAN", "VK"))
    ap.add_argument("--voix", nargs=2, metavar=("SON_DEPOSE", "VOIX"), help="ex. --voix audio.wav P3-V05")
    ap.add_argument("--placer", nargs=2, metavar=("CLIP_BRUT", "PLAN"), help="attribue un clip (ex. non attribué) à un plan")
    a = ap.parse_args()
    r = Rangeur(a.histoire, a.partie)
    nouveaux, pour = r.vider_inbox(a.pour)
    if nouveaux:
        r.attribuer(nouveaux, pour)
    if a.decaler:
        r.decaler(a.decaler, a.de)
    if a.placer:
        r.placer(*a.placer)
    if a.echanger:
        r.echanger(*a.echanger)
    if a.voix:
        r.forcer_voix(*a.voix)
    r.identifier_voix()
    r.choisir_versions()
    if a.version:
        r.imposer_version(*a.version)
    r.materialiser()
    r.sources_voix()
    planche = r.planche()
    rapport, complet = r.bilan()
    r.sauver()
    print(rapport.read_text(encoding="utf-8"))
    print(f"PLANCHE : {planche}")
    print("COMPLET" if complet else "INCOMPLET")
    sys.exit(0 if complet else 1)


if __name__ == "__main__":
    main()
