#!/usr/bin/env python3
"""Monte une partie à partir de series/<histoire>/P<n>/decoupage.json — version simple.

    python3 montage/monte_episode.py <histoire> P<n>

Ce que fait le montage, et rien d'autre :
1. les clips dans l'ordre du découpage, chacun coupé à sa durée (image jamais modifiée,
   seulement mise au format 1080x1920) ;
2. le son des clips Grok tel quel (voix + ambiance). Une réplique à l'écran plus longue que son
   plan continue sur le plan suivant (L-cut), dont le son est baissé pendant ce temps ;
   les répliques hors champ (clips voix rangés par /range) sont posées par-dessus ;
3. une musique de fond basse qui baisse quand on parle ;
4. les sous-titres karaoké : 1 à 3 mots, Anton, blanc à contour noir, le mot clé en vert ;
5. une transition éclair (+ whoosh) UNIQUEMENT quand le lieu change (champ « decor »),
   des coupes sèches partout ailleurs ;
6. un noir court puis la carte « PARTIE N » centrée (+ boom).
Un plan « flashback »: true passe en noir et blanc, son coupé (seulement si le découpage le demande).

Sortie : export/P<n>_final.mp4 ; build/timeline.json est lu par controle_episode.py (lancé à la fin).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignement import aligner  # noqa: E402
from commun import (AVANCE_VOIX, FINAL_LUFS, FINAL_TP, FPS, H, JETER_DEBUT, MODELES,  # noqa: E402
                    MUSIQUE, POLICES, SERIES, SFX, SR, VOIX_LUFS, W, duree_media, ecrire_wav,
                    ffmpeg_vers_x264, gain_db, lire_audio, lire_images, mesure_lufs, parties_vertes,
                    run, tirer_fichier)

ECLAIR_IMAGES = 10               # whip pan : 5 dernières images de A + 5 premières de B
NOIR_FIN = 0.3                   # s de noir avant la carte
CARTE = 1.4                      # s de carte « PARTIE N »
MUSIQUE_PAROLE_DB = -20.0        # musique sous les voix (relatif aux voix)
MUSIQUE_SEULE_DB = -12.0         # musique quand personne ne parle
L_CUT_SOUS_DB = -14.0            # son d'un plan pendant que la réplique d'avant déborde dessus
GAIN_CLIP_MAX_DB = 12.0          # correction de niveau d'un clip Grok, plafonnée
POLICE, TAILLE, MOT_CLE, Y_SOUS_TITRES = "Anton", 134, "#39FF14", 1280
MUSIQUE_DEFAUT = ("tension", "epique", "triste", "victoire")


def ass_temps(t: float) -> str:
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass_couleur(hexa: str) -> str:
    hexa = hexa.lstrip("#")
    return f"&H{hexa[4:6]}{hexa[2:4]}{hexa[0:2]}&".upper()


class Monteur:
    def __init__(self, histoire: str, partie: str):
        self.n = int(partie.upper().lstrip("P"))
        self.serie = SERIES / histoire
        self.dossier = self.serie / f"P{self.n}"
        self.build = self.dossier / "build"
        self.export = self.dossier / "export"
        for d in (self.build, self.export, self.build / "voix"):
            d.mkdir(parents=True, exist_ok=True)
        self.manquants: list[str] = []
        self.avertissements: list[str] = []

    def log(self, msg: str):
        print(f"[P{self.n}] {msg}", flush=True)

    def chemin(self, rel: str) -> Path:
        return self.dossier / rel

    # ------------------------------------------------------------ découpage
    def charger(self):
        d = json.loads((self.dossier / "decoupage.json").read_text(encoding="utf-8"))
        self.dec = d
        self.plans = d["plans"]
        avec_decor = any(p.get("decor") for p in self.plans)
        t = 0.0
        for i, p in enumerate(self.plans):
            if not p.get("duree"):
                raise SystemExit(f"{p.get('id', i + 1)} : champ « duree » manquant dans decoupage.json")
            p.setdefault("voix", [])
            # éclair = changement de lieu ; coupe sèche partout ailleurs
            if i == 0:
                p["_eclair"] = False
            elif avec_decor:
                p["_eclair"] = bool(p.get("decor")) and p.get("decor") != self.plans[i - 1].get("decor")
            else:
                p["_eclair"] = p.get("transition_entree") == "eclair"
            f0 = round(t * FPS)
            t += float(p["duree"])
            p["_f0"], p["_f1"] = f0, round(t * FPS)
            p["_debut"], p["_fin"] = f0 / FPS, p["_f1"] / FPS
        self.fin_plans = self.plans[-1]["_fin"]
        self.duree_totale = self.fin_plans + NOIR_FIN + CARTE
        sources_f = self.dossier / "voix.json"
        self.sources = json.loads(sources_f.read_text(encoding="utf-8")) if sources_f.exists() else {}

    # --------------------------------------------------------------- images
    def couper(self):
        """Chaque plan : son clip depuis son « in », sur sa durée exacte. Aucun filtre d'image."""
        for i, p in enumerate(self.plans):
            N = p["_f1"] - p["_f0"]
            p["_segment"] = self.build / f"seg_{i:02d}.mp4"
            clip = self.chemin(p["clip"]) if p.get("clip") else None
            p["_manquant"] = clip is None or not clip.exists()
            if p["_manquant"]:
                self.manquants.append(f"clip {p.get('clip')} ({p['id']})")
                run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x5a5a5a:s={W}x{H}:r={FPS}",
                     "-vf", f"drawtext=fontfile={POLICES / 'Anton-Regular.ttf'}:text='MANQUANT {p['id']}':"
                            f"fontsize=110:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2",
                     "-frames:v", str(N)] + ffmpeg_vers_x264(p["_segment"]))
                continue
            nat = self.native(p)
            if p.get("in") is not None:
                t_in = float(p["in"])
            elif nat:                                  # réplique à l'écran : on part juste avant la phrase
                t_in = max(0.0, nat["debut"] - AVANCE_VOIX)
            else:
                t_in = JETER_DEBUT
            p["_in"], p["_duree_clip"] = t_in, duree_media(clip)
            if t_in + N / FPS > p["_duree_clip"] + 0.02:
                self.avertissements.append(f"**{p['id']}** — clip de {p['_duree_clip']:.1f} s trop court pour "
                                           f"{N / FPS:.1f} s : dernière image figée")
            f = [f"fps={FPS}", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1"]
            if p.get("flashback"):
                f.append("hue=s=0")
            f += ["tpad=stop_mode=clone:stop_duration=3", f"trim=end_frame={N},setpts=PTS-STARTPTS,format=yuv420p"]
            self.log(f"plan {p['id']} : {t_in:.2f} → {t_in + N / FPS:.2f} s du clip"
                     + (" · éclair à l'entrée" if p["_eclair"] else ""))
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t_in:.3f}", "-t", f"{N / FPS + 1:.3f}", "-i", str(clip),
                 "-vf", ",".join(f)] + ffmpeg_vers_x264(p["_segment"]))

    def eclairs(self):
        """Whip pan sur les 5 dernières images de A et les 5 premières de B (durée inchangée)."""
        demi = ECLAIR_IMAGES // 2
        for i in range(1, len(self.plans)):
            a, b = self.plans[i - 1], self.plans[i]
            if not b["_eclair"]:
                continue
            na = a["_f1"] - a["_f0"]
            A = lire_images(a["_segment"], W, H, filtre=f"trim=start_frame={na - demi},setpts=PTS-STARTPTS")
            B = lire_images(b["_segment"], W, H, filtre=f"trim=end_frame={demi},setpts=PTS-STARTPTS")
            A = [A[min(k, len(A) - 1)] for k in range(demi)]
            B = [B[min(k, len(B) - 1)] for k in range(demi)]
            p = (np.arange(ECLAIR_IMAGES) + 0.5) / ECLAIR_IMAGES
            e = p * p * p * (p * (p * 6 - 15) + 10)
            pos = (e * W).astype(int)
            vit = np.abs(np.diff(np.concatenate([[0], e, [1]]) * W))
            vit = np.maximum(vit[:-1], vit[1:])
            images = []
            for k in range(ECLAIR_IMAGES):
                ia, ib = A[min(k, demi - 1)], B[max(0, k - demi)]
                bande = np.concatenate([ia, ib], axis=1).astype(np.float32)
                images.append(_flou_horizontal(bande[:, pos[k]:pos[k] + W], int(np.clip(vit[k] * 0.9, 6, 260))))
            b["_eclair_f"] = self.build / f"eclair_{i:02d}.mp4"
            run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                 "-r", str(FPS), "-i", "-"] + ffmpeg_vers_x264(b["_eclair_f"]),
                entree=np.stack(images).astype(np.uint8).tobytes())
            self.log(f"éclair {a['id']} → {b['id']} (changement de lieu)")

    # ----------------------------------------------------------------- voix
    def native(self, p: dict) -> dict | None:
        """La réplique dite dans le clip du plan lui-même (voix.json, source « clip »)."""
        for v in p["voix"]:
            src = self.sources.get(v.get("id") or Path(v["fichier"]).stem)
            if src and src.get("source") == "clip" and Path(src["clip"]) == Path(p.get("clip") or ""):
                return src
        return None

    def poser_voix(self):
        """Répliques : à l'écran (dans le son du clip) ou hors champ (clip voix nettoyé)."""
        self.voix = []
        fin_prec = -1.0
        for p in self.plans:
            for k, v in enumerate(p["voix"]):
                vid = v.get("id") or Path(v["fichier"]).stem
                src = self.sources.get(vid) or {}
                rec = {"id": vid, "plan": p["id"], "texte": v["texte"], "taux": src.get("taux"),
                       "non_reconnus": src.get("non_reconnus", [])}
                if src.get("source") == "clip" and Path(src["clip"]) == Path(p.get("clip") or "") \
                        and not p["_manquant"]:
                    debut = p["_debut"] + src["debut"] - p["_in"]
                    fin = p["_debut"] + src["fin"] - p["_in"]
                    wav = self.build / "voix" / f"{vid}.wav"     # pour l'alignement des sous-titres
                    a = max(0.0, src["debut"] - 0.1)
                    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}",
                         "-t", f"{src['fin'] + 0.25 - a:.3f}", "-i", str(self.chemin(p["clip"])),
                         "-vn", "-ar", str(SR), "-ac", "1", str(wav)])
                    rec.update(source="clip", fichier=wav, debut=round(p["_debut"] + a - p["_in"], 3),
                               fin=round(fin, 3))
                    rec["_parole_debut"] = debut
                else:
                    f = self.chemin(src["fichier"]) if src.get("source") == "voix" else self.chemin(v["fichier"])
                    if not f.exists():
                        self.manquants.append(f"voix {vid} ({p['id']})")
                        continue
                    debut = max(p["_debut"] + AVANCE_VOIX, fin_prec + 0.2) if k == 0 else fin_prec + 0.2
                    if p.get("silence_avant") and k == 0:
                        debut = max(debut, fin_prec + float(p["silence_avant"]))
                    rec.update(source="voix", fichier=f, debut=round(debut, 3),
                               fin=round(debut + duree_media(f), 3))
                if self.voix and rec["debut"] < self.voix[-1]["fin"] - 0.3:
                    self.avertissements.append(
                        f"**{p['id']}** — la réplique {vid} chevauche {self.voix[-1]['id']} de "
                        f"{self.voix[-1]['fin'] - rec['debut']:.1f} s → allonger les plans entre les deux")
                if rec["fin"] > self.fin_plans + 0.1:
                    self.avertissements.append(f"**{p['id']}** — la réplique {vid} est coupée par la fin "
                                               f"({rec['fin'] - self.fin_plans:.1f} s de trop) → allonger le dernier plan")
                fin_prec = rec["fin"]
                self.voix.append(rec)

    def sous_titres(self) -> list[dict]:
        cache_f = self.build / "alignement_cache.json"
        cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
        evts = []
        for v in self.voix:
            al = aligner(v["fichier"], v["texte"], cache)
            v["methode_synchro"] = al["methode"]
            if v["taux"] is None:
                v["taux"], v["non_reconnus"] = al.get("taux"), al.get("non_reconnus", [])
            mots = [(m, v["debut"] + a, v["debut"] + b) for m, a, b in al["mots"]]
            v["parole"] = (mots[0][1], mots[-1][2]) if mots else (v["debut"], v["fin"])
            groupes, cur = [], []
            for j, (m, a, b) in enumerate(mots):
                cur.append((m, a, b))
                long_ = j + 1 < len(mots) and sum(len(x[0]) for x in cur) + len(mots[j + 1][0]) > 15
                if len(cur) == 3 or re.search(r"[.,!?…;:]$", m) or long_:
                    groupes.append(cur)
                    cur = []
            if cur:
                groupes.append(cur)
            for g, grp in enumerate(groupes):
                fin = grp[-1][2] + 0.15
                if g + 1 < len(groupes) and groupes[g + 1][0][1] - grp[-1][2] < 0.4:
                    fin = groupes[g + 1][0][1]
                evts.append({"debut": grp[0][1], "fin": fin, "mots": [x[0] for x in grp]})
        cache_f.write_text(json.dumps(cache, ensure_ascii=False))
        evts.sort(key=lambda e: e["debut"])
        for k in range(len(evts) - 1):
            evts[k]["fin"] = min(evts[k]["fin"], evts[k + 1]["debut"])
        for e in evts:
            e["fin"] = min(e["fin"], self.fin_plans - 0.5 / FPS)   # rien sur le noir de fin
        return [e for e in evts if e["fin"] - e["debut"] > 0.04]

    # ------------------------------------------------------------------ son
    def mixer(self) -> Path:
        n = int(round(self.duree_totale * SR))
        coupe = int(round(self.fin_plans * SR))
        bus_c, bus_m, bus_s = (np.zeros(n, np.float32) for _ in range(3))

        def poser(bus, sig, t):
            a = int(round(t * SR))
            if a < 0:
                sig, a = sig[-a:], 0
            b = min(n, a + len(sig))
            if b > a:
                bus[a:b] += sig[: b - a]

        def fondu(sig, ms=12):
            r = min(len(sig) // 2, int(ms / 1000 * SR))
            if r:
                sig[:r] *= np.linspace(0, 1, r)
                sig[-r:] *= np.linspace(1, 0, r)
            return sig

        # son des clips, tel quel (un gain par clip pour égaliser les clips Grok entre eux)
        deborde_jusqua = -1.0
        for p in self.plans:
            if p["_manquant"] or p.get("flashback"):
                continue
            clip = self.chemin(p["clip"])
            nat = next((v for v in self.voix if v["plan"] == p["id"] and v["source"] == "clip"), None)
            longueur = p["_fin"] - p["_debut"]
            if nat:                                    # L-cut : la phrase va jusqu'au bout
                longueur = max(longueur, nat["fin"] + 0.25 - p["_debut"])
            tmp = self.build / "son_plan.wav"
            try:
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{p['_in']:.3f}", "-t", f"{longueur:.3f}",
                     "-i", str(clip), "-vn", "-ar", str(SR), "-ac", "1", str(tmp)])
                niveau = mesure_lufs(clip)["input_i"]
            except Exception:
                continue                                # clip sans son
            if not np.isfinite(niveau) or niveau < -60:
                continue
            sig = gain_db(lire_audio(tmp), float(np.clip(VOIX_LUFS - niveau, -GAIN_CLIP_MAX_DB, GAIN_CLIP_MAX_DB)))
            if deborde_jusqua > p["_debut"]:            # la réplique d'avant parle encore : on baisse dessous
                k = min(len(sig), int((deborde_jusqua - p["_debut"]) * SR))
                sig[:k] *= 10 ** (L_CUT_SOUS_DB / 20)
            poser(bus_c, fondu(sig), p["_debut"])
            if nat:
                deborde_jusqua = p["_debut"] + longueur
        for v in self.voix:                            # répliques hors champ, par-dessus
            if v["source"] == "voix":
                sig = lire_audio(v["fichier"])
                poser(bus_c, gain_db(sig, VOIX_LUFS - mesure_lufs(v["fichier"])["input_i"]), v["debut"])
        bus_c[coupe:] = 0.0

        # musique de fond : basse, plus basse encore quand on parle
        defaut = next((m for m in MUSIQUE_DEFAUT if any((MUSIQUE / m).glob("*.*"))), "tension")
        pistes = self.dec.get("musique") or [{"de": 0.0, "a": None, "piste": defaut}]
        self.musiques = []
        for k, m in enumerate(pistes):
            src = MUSIQUE / m["piste"]
            f = tirer_fichier(src, f"musique-{k}") if src.is_dir() else (src if src.exists() else None)
            if f is None:
                self.avertissements.append(f"**musique** — rien dans assets/musique/{m['piste']}")
                continue
            de = float(m.get("de", 0.0))
            a = min(float(m["a"]) if m.get("a") is not None else self.fin_plans, self.fin_plans)
            lg = int((a - de) * SR)
            if lg <= 0:
                continue
            sig = gain_db(lire_audio(f), VOIX_LUFS - mesure_lufs(f)["input_i"])
            sig = np.tile(sig, int(np.ceil(lg / max(1, len(sig)))))[:lg]
            poser(bus_m, fondu(sig, 300), de)
            self.musiques.append({"fichier": f.name, "de": de, "a": a})
        parle = np.zeros(n, np.float32)
        for v in self.voix:
            a, b = v.get("parole", (v["debut"], v["fin"]))
            parle[int(max(0, a - 0.15) * SR):int((b + 0.25) * SR)] = 1.0
        env = _lisser(parle)
        bus_m *= 10 ** ((MUSIQUE_SEULE_DB + (MUSIQUE_PAROLE_DB - MUSIQUE_SEULE_DB) * env) / 20)
        bus_m[coupe:] = 0.0
        ecrire_wav(self.build / "bus_musique.wav", bus_m)       # pour vérifier le ducking

        # bruitages : un whoosh par éclair, un boom sur la carte
        deja: set = set()
        for p in self.plans:
            if p["_eclair"]:
                f = tirer_fichier(SFX / "whoosh", f"whoosh-{p['id']}", deja)
                if f:
                    deja.add(f.name)
                    poser(bus_s, gain_db(lire_audio(f), -8.0), p["_debut"] - 0.15)
        f = tirer_fichier(SFX / "boom", "fin")
        if f:
            poser(bus_s, gain_db(lire_audio(f), -2.0), self.fin_plans + NOIR_FIN)

        mix = bus_c + bus_m + bus_s
        brut = self.build / "mix_brut.wav"
        ecrire_wav(brut, mix / max(1.0, float(np.abs(mix).max())))
        sortie = self.build / "mix.wav"
        m = mesure_lufs(brut)
        g = FINAL_LUFS - m["input_i"]
        for _ in range(3):                              # -14 LUFS, true peak -1 dBTP
            limite = "" if m["input_tp"] + g <= FINAL_TP - 0.2 else \
                f",alimiter=limit={10 ** ((FINAL_TP - 1.0) / 20):.4f}:attack=1:release=60:level=disabled"
            run(["ffmpeg", "-v", "error", "-y", "-i", str(brut), "-af", f"volume={g:.2f}dB{limite}",
                 "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(sortie)])
            mf = mesure_lufs(sortie)
            if abs(mf["input_i"] - FINAL_LUFS) <= 0.3:
                break
            g += FINAL_LUFS - mf["input_i"]
        self.niveau = {"lufs": round(mf["input_i"], 1), "true_peak": round(mf["input_tp"], 1)}
        return sortie

    # ------------------------------------------------------- sous-titres ASS
    def ecrire_ass(self, evts: list[dict]) -> Path:
        pil = ImageFont.truetype(str(POLICES / "Anton-Regular.ttf"), TAILLE)
        blanc, vert = ass_couleur("#FFFFFF"), ass_couleur(MOT_CLE)
        lignes = []
        for e in evts:
            mots = [aff(m) for m in e["mots"] if aff(m)]
            s = min(1.0, 820 / (pil.getlength(" ".join(mots).upper()) + 20))
            texte = " ".join("".join(f"{{\\c{vert}}}{x.upper()}{{\\c{blanc}}}" if est_vert else x.upper()
                                     for x, est_vert in parties_vertes(m)) for m in mots)
            a, b = round(112 * s), round(100 * s)
            lignes.append(f"Dialogue: 1,{ass_temps(e['debut'])},{ass_temps(e['fin'])},SousTitre,,0,0,0,,"
                          f"{{\\an5\\pos(540,{Y_SOUS_TITRES})\\fscx{a}\\fscy{a}\\t(0,90,\\fscx{b}\\fscy{b})}}{texte}")
        c0 = self.fin_plans + NOIR_FIN
        titre = self.dec.get("titre_carte") or f"PARTIE {self.n}"
        lignes.append(f"Dialogue: 9,{ass_temps(c0)},{ass_temps(self.duree_totale)},Carte,,0,0,0,,"
                      f"{{\\an5\\pos(540,960)\\fad(150,0)}}{titre}")
        st = [x.replace("{POLICE}", POLICE).replace("{TAILLE}", str(TAILLE))
              for x in (MODELES / "sous_titres.ass").read_text(encoding="utf-8").splitlines()
              if x.startswith("Style:")]
        st += [x for x in (MODELES / "carte_partie.ass").read_text(encoding="utf-8").splitlines()
               if x.startswith("Style:")]
        ass = self.build / f"P{self.n}.ass"
        ass.write_text(
            "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n"
            "ScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
            "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + "\n".join(st) +
            "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
            + "\n".join(lignes) + "\n", encoding="utf-8")
        return ass

    # ------------------------------------------------------------ assemblage
    def assembler(self, ass: Path, mix: Path) -> Path:
        demi = ECLAIR_IMAGES // 2
        entrees, chaine = [], []
        for i, p in enumerate(self.plans):
            N = p["_f1"] - p["_f0"]
            if p.get("_eclair_f"):
                entrees.append(p["_eclair_f"])
                chaine.append(f"[{len(entrees) - 1}:v]setpts=PTS-STARTPTS")
            debut = demi if p.get("_eclair_f") else 0
            fin = N - demi if i + 1 < len(self.plans) and self.plans[i + 1].get("_eclair_f") else N
            entrees.append(p["_segment"])
            chaine.append(f"[{len(entrees) - 1}:v]trim=start_frame={debut}:end_frame={fin},setpts=PTS-STARTPTS")
        fc = [f"{c}[v{k}]" for k, c in enumerate(chaine)]
        fc.append(f"color=c=black:s={W}x{H}:r={FPS}:d={NOIR_FIN + CARTE:.4f},format=yuv420p[vfin]")
        fc.append("".join(f"[v{k}]" for k in range(len(chaine))) + f"[vfin]concat=n={len(chaine) + 1}:v=1:a=0[vc]")
        fc.append(f"[vc]ass={ass}:fontsdir={POLICES}[v]")
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for e in entrees:
            cmd += ["-i", str(e)]
        final = self.export / f"P{self.n}_final.mp4"
        cmd += ["-i", str(mix), "-filter_complex", ";".join(fc), "-map", "[v]", "-map", f"{len(entrees)}:a",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-c:v", "libx264", "-preset", "medium",
                "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{self.duree_totale:.4f}",
                "-movflags", "+faststart", str(final)]
        self.log("assemblage final")
        run(cmd)
        return final

    def monter(self) -> Path:
        self.charger()
        self.couper()
        self.eclairs()
        self.poser_voix()
        evts = self.sous_titres()
        mix = self.mixer()
        final = self.assembler(self.ecrire_ass(evts), mix)
        data = {"partie": self.n, "final": str(final), "duree_totale": round(self.duree_totale, 2),
                "plans": len(self.plans), "eclairs": [p["id"] for p in self.plans if p["_eclair"]],
                "manquants": self.manquants, "avertissements": self.avertissements, "niveau": self.niveau,
                "musique": self.musiques,
                "voix": [{"id": v["id"], "plan": v["plan"], "texte": v["texte"], "source": v["source"],
                          "taux": v["taux"], "non_reconnus": v["non_reconnus"]} for v in self.voix]}
        (self.build / "timeline.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        return final


def aff(mot: str) -> str:
    """Mot affiché : sans ponctuation de fin, casse d'origine (pour repérer le mot clé)."""
    return re.sub(r"[.,;:…!?]+$", "", mot)


def _flou_horizontal(img: np.ndarray, largeur: int) -> np.ndarray:
    if largeur <= 1:
        return img
    g = largeur // 2
    pad = np.pad(img, ((0, 0), (g + 1, largeur - g), (0, 0)), mode="edge")
    c = np.cumsum(pad, axis=1, dtype=np.float32)
    return np.clip((c[:, largeur:largeur + img.shape[1]] - c[:, :img.shape[1]]) / largeur, 0, 255)


def _lisser(cible: np.ndarray) -> np.ndarray:
    """Enveloppe de ducking : descend en 80 ms, remonte en 400 ms."""
    pas = SR // 100
    n = len(cible) // pas + 1
    c = np.pad(cible, (0, n * pas - len(cible))).reshape(n, pas).max(axis=1)
    env = np.zeros(n, np.float32)
    att, rel = 1 - np.exp(-1 / 8), 1 - np.exp(-1 / 40)
    for k in range(1, n):
        env[k] = env[k - 1] + (att if c[k] > env[k - 1] else rel) * (c[k] - env[k - 1])
    return np.repeat(env, pas)[: len(cible)]


def main():
    ap = argparse.ArgumentParser(description="Monte une partie depuis decoupage.json")
    ap.add_argument("histoire")
    ap.add_argument("partie", help="P1, P2…")
    ap.add_argument("--sans-controle", action="store_true")
    a = ap.parse_args()
    m = Monteur(a.histoire, a.partie)
    final = m.monter()
    m.log(f"OK → {final}")
    if not a.sans_controle:
        subprocess.run([sys.executable, str(Path(__file__).with_name("controle_episode.py")),
                        a.histoire, a.partie], check=False)


if __name__ == "__main__":
    main()
