#!/usr/bin/env python3
"""Monte une partie à partir de series/<histoire>/P<n>/decoupage.json.

    python3 montage/monte_episode.py <histoire> P<n> [--forcer]

Sortie : export/P<n>_final.mp4 (+ build/timeline.json lu par controle_episode.py,
qui est lancé à la fin et produit export/P<n>_rapport.md et export/P<n>_planche.jpg).

La grammaire (rythme, transitions, sous-titres, son) est dans le brief et
dans commun.py ; ce script ne change jamais l'histoire : il signale.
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
from commun import (AVANCE_VOIX, ECLAIR_DEMI, ECLAIR_IMAGES, ECLAIR_POST, FINAL_LUFS,  # noqa: E402
                    FINAL_TP, FLASH_IMAGES, FPS, H, J_CUT, JETER_DEBUT, JETER_FIN, MODELES,
                    MUSIQUE, MUSIQUE_REMONTEE_DB, MUSIQUE_SOUS_VOIX_DB, POLICES, PUSH_IN,
                    SEUIL_IMMOBILE, SERIES, SFX, SILENCE_MAX_REPLIQUES, SR, VOIX_LUFS, W, courbe_mouvement, duree_media,
                    ecrire_wav, ffmpeg_vers_x264, gain_db, lire_audio, lire_images, mesure_lufs,
                    mot_est_vert, parties_vertes, run, tirer_fichier)
from grammaire import charger, ligne_de_temps, valider  # noqa: E402

SFX_GAIN_DEFAUT = {"whoosh": -8.0, "boom": -2.0, "heartbeat": -6.0, "crowd": -10.0,
                   "impact": -4.0, "notification": -6.0}


def ass_temps(t: float) -> str:
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass_couleur(hexa: str) -> str:
    hexa = hexa.lstrip("#")
    return f"&H{hexa[4:6]}{hexa[2:4]}{hexa[0:2]}&".upper()


class Monteur:
    def __init__(self, histoire: str, partie: str, forcer: bool = False):
        self.n = int(partie.upper().lstrip("P"))
        self.serie = SERIES / histoire
        self.dossier = self.serie / f"P{self.n}"
        self.build = self.dossier / "build"
        self.export = self.dossier / "export"
        self.overlays = self.dossier / "overlays"
        for d in (self.build, self.export, self.overlays):
            d.mkdir(parents=True, exist_ok=True)
        self.forcer = forcer
        self.journal = {"manquants": [], "avertissements": [], "banques_vides": set(),
                        "decisions": {}, "erreurs_grammaire": []}
        bible = self.serie / "bible.json"
        self.bible = json.loads(bible.read_text(encoding="utf-8")) if bible.exists() else {}

    # ------------------------------------------------------------------ utils
    def log(self, msg: str):
        print(f"[P{self.n}] {msg}", flush=True)

    def avert(self, plan: str, msg: str, correction: str = ""):
        self.journal["avertissements"].append(f"**{plan}** — {msg}" + (f" → {correction}" if correction else ""))

    def chemin(self, rel: str) -> Path:
        return self.dossier / rel

    # ------------------------------------------------------------- étapes
    def monter(self) -> Path:
        self.dec = charger(self.dossier / "decoupage.json")
        verdict = valider(self.dec)
        self.journal["avertissements"] += verdict.avertissements
        if verdict.erreurs:
            self.journal["erreurs_grammaire"] = verdict.erreurs
            texte = "\n".join(f"- {e}" for e in verdict.erreurs)
            if not self.forcer:
                (self.export / f"P{self.n}_grammaire.md").write_text(
                    f"# P{self.n} — découpage refusé\n\nLe découpage ne respecte pas la grammaire. "
                    f"À corriger par le créatif (rien n'a été monté) :\n\n{texte}\n", encoding="utf-8")
                self.log("DÉCOUPAGE REFUSÉ :\n" + texte)
                raise SystemExit(2)
            self.log("Erreurs de grammaire ignorées (--forcer) :\n" + texte)

        self.plans = self.dec["plans"]
        self.tl = ligne_de_temps(self.dec)
        self.fin_plans = self.tl[-1]["fin"]
        self.f_fin = self.tl[-1]["f1"]
        fin = self.dec["fin"]
        self.f_noir = round(fin["noir"] * FPS)
        self.f_carte = round(fin["carte"] * FPS)
        self.duree_totale = (self.f_fin + self.f_noir + self.f_carte) / FPS

        self.analyser_clips()
        self.rendre_segments()
        self.rendre_transitions()
        voix = self.placer_voix()
        evts = self.sous_titres(voix)
        mix = self.mixer(voix)
        ass = self.ecrire_ass(evts)
        final = self.assembler(ass, mix)
        self.ecrire_timeline(voix, evts, final)
        return final

    # ------------------------------------------------------------ analyse
    def analyser_clips(self):
        n = len(self.plans)
        for i, p in enumerate(self.plans):
            tl = self.tl[i]
            v = float(p["vitesse"])
            N = tl["f1"] - tl["f0"]
            pre = ECLAIR_DEMI if p["transition_entree"] == "eclair" else 0
            post = ECLAIR_POST if i + 1 < n and self.plans[i + 1]["transition_entree"] == "eclair" else 0
            dec = {"N": N, "pre": pre, "post": post, "manquant": False, "push_in": False,
                   "mouvement": None, "in": None, "out": None}
            clip = self.chemin(p["clip"]) if p.get("clip") else None
            if clip is None or not clip.exists():
                dec["manquant"] = True
                self.journal["manquants"].append(f"clip {p.get('clip')} ({p['id']})")
                self.journal["decisions"][p["id"]] = dec
                continue
            D = duree_media(clip)
            L = N / FPS * v
            courbe, pas = courbe_mouvement(clip)
            lo, hi = JETER_DEBUT, D - JETER_FIN
            if p["in"] is not None:
                t_in = float(p["in"])
            elif p["voix"]:
                t_in = lo
            else:  # plan sans voix : la portion où ça bouge le plus
                meilleurs, t_in = -1.0, lo
                for s in np.arange(lo, max(lo, hi - L) + 1e-6, pas):
                    a, b = int(s / pas), max(int(s / pas) + 1, int((s + L) / pas))
                    m = float(courbe[a:b].mean()) if b <= len(courbe) else -1
                    if m > meilleurs:
                        meilleurs, t_in = m, float(s)
            if t_in + L > hi + 1e-3:
                self.avert(p["id"], f"clip trop court ({D:.2f} s) pour {N / FPS:.2f} s à vitesse {v} "
                                    f"en évitant les {JETER_FIN} s de fin : dernière image figée",
                           "allonger le clip ou raccourcir le plan")
            a, b = int(t_in / pas), max(int(t_in / pas) + 1, int((t_in + L) / pas))
            mouv = float(courbe[a:b].mean()) if a < len(courbe) else 0.0
            dec.update({"in": round(t_in, 3), "out": round(t_in + L, 3), "duree_clip": round(D, 3),
                        "mouvement": round(mouv, 2)})
            if p["camera"] == "push_in" or (p["camera"] == "auto" and mouv < SEUIL_IMMOBILE):
                dec["push_in"] = True
            self.journal["decisions"][p["id"]] = dec

    # ----------------------------------------------------------- segments
    def rendre_segments(self):
        police = POLICES / "Anton-Regular.ttf"
        for i, p in enumerate(self.plans):
            dec = self.journal["decisions"][p["id"]]
            total = dec["pre"] + dec["N"] + dec["post"]
            sortie = self.build / f"seg_{i:02d}.mp4"
            dec["segment"] = sortie.name
            dec["images_segment"] = total
            if dec["manquant"]:
                carton = self.build / f"manquant_{i:02d}.txt"
                carton.write_text(f"MANQUANT\n{p['id']}", encoding="utf-8")
                run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                     f"color=c=0x5a5a5a:s={W}x{H}:r={FPS}",
                     "-vf", f"drawtext=fontfile={police}:textfile={carton}:fontsize=130:fontcolor=white:"
                            f"x=(w-text_w)/2:y=(h-text_h)/2-300:line_spacing=24",
                     "-frames:v", str(total)] + ffmpeg_vers_x264(sortie))
                continue
            v = float(p["vitesse"])
            pre_s = dec["pre"] / FPS * v
            post_s = dec["post"] / FPS * v
            a = dec["in"] - pre_s
            ss = max(0.0, a)
            pad_debut = (ss - a) / v               # secondes de sortie à combler au début
            longueur = dec["out"] + post_s - ss + 0.5
            f = ["setpts=PTS-STARTPTS"]
            if abs(v - 1) > 1e-3:
                f.append(f"setpts=PTS/{v}")
            if v < 0.999:
                f.append(f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
            else:
                f.append(f"fps={FPS}")
            zp = p["zoom_punch"]
            if zp:
                e, (cx, cy) = float(zp["echelle"]), zp["centre"]
                f.append(f"crop=w=iw/{e}:h=ih/{e}:x='clip({cx}*iw-ow/2,0,iw-ow)':y='clip({cy}*ih-oh/2,0,ih-oh)'")
            if p["flashback"]:  # grain posé avant l'agrandissement : plus fin à l'œil, bien moins lourd à encoder
                f.append("hue=s=0,eq=contrast=1.08:brightness=-0.02,noise=alls=8:allf=t")
            f.append(f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1")
            if pad_debut > 0:
                f.append(f"tpad=start_mode=clone:start_duration={pad_debut:.4f}")
            f.append("tpad=stop_mode=clone:stop_duration=3")
            if dec["push_in"]:
                pre, N = dec["pre"], dec["N"]
                z = f"1+{PUSH_IN}*min(max((on-{pre})/{N},0),1)"
                f.append(f"scale={2 * W}:{2 * H}:flags=lanczos,"
                         f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}")
            if p["flashback"]:
                f.append("vignette=angle=PI/4.2")
            if p["transition_entree"] == "flash_blanc":
                f.append(f"fade=t=in:st={dec['pre'] / FPS:.4f}:d={FLASH_IMAGES / FPS:.4f}:color=white")
            f.append(f"trim=end_frame={total},setpts=PTS-STARTPTS,format=yuv420p")
            self.log(f"segment {p['id']} ({total} images{', ralenti' if v < 1 else ''}"
                     f"{', push-in' if dec['push_in'] else ''})")
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.4f}", "-t", f"{longueur:.4f}",
                 "-i", str(self.chemin(p["clip"])), "-vf", ",".join(f)] + ffmpeg_vers_x264(sortie))

    # -------------------------------------------------------- transitions
    def _images(self, seg: Path, indices: list[int]) -> dict[int, np.ndarray]:
        a, b = min(indices), max(indices)
        im = lire_images(seg, W, H, filtre=f"trim=start_frame={a}:end_frame={b + 1},setpts=PTS-STARTPTS")
        return {k: im[min(k - a, len(im) - 1)] for k in indices}

    def rendre_transitions(self):
        """Éclair (whip pan) : A part à gauche, B arrive de la droite, flou de mouvement horizontal,
        speed ramp sur les 4 dernières images de A. Calculé image par image en numpy."""
        rampe = [0, 1, 2, 3, 4, 5, 7, 9, 11, 13]       # avance de A (les 4 dernières images x2)
        for i in range(1, len(self.plans)):
            if self.plans[i]["transition_entree"] != "eclair":
                continue
            da = self.journal["decisions"][self.plans[i - 1]["id"]]
            db = self.journal["decisions"][self.plans[i]["id"]]
            ia = [da["pre"] + da["N"] - ECLAIR_DEMI + r for r in rampe]
            ib = [db["pre"] - ECLAIR_DEMI + k for k in range(ECLAIR_IMAGES)]
            A = self._images(self.build / da["segment"], ia)
            B = self._images(self.build / db["segment"], ib)
            p = (np.arange(ECLAIR_IMAGES) + 0.5) / ECLAIR_IMAGES
            e = p * p * p * (p * (p * 6 - 15) + 10)            # smootherstep : très rapide au milieu
            pos = (e * W).astype(int)
            vit = np.abs(np.diff(np.concatenate([[0], e, [1]]) * W))
            vit = np.maximum(vit[:-1], vit[1:])
            images = []
            for k in range(ECLAIR_IMAGES):
                bande = np.concatenate([A[ia[k]], B[ib[k]]], axis=1).astype(np.float32)
                vue = bande[:, pos[k]:pos[k] + W]
                images.append(_flou_horizontal(vue, int(np.clip(vit[k] * 0.9, 6, 260))))
            sortie = self.build / f"eclair_{i:02d}.mp4"
            run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ffmpeg_vers_x264(sortie),
                entree=np.stack(images).astype(np.uint8).tobytes())
            db["eclair"] = sortie.name
            self.log(f"éclair {self.plans[i - 1]['id']} → {self.plans[i]['id']}")

    # --------------------------------------------------------------- voix
    def placer_voix(self) -> list[dict]:
        placees, fin_prec, plan_prec = [], -1.0, -9
        for i, p in enumerate(self.plans):
            t0 = self.tl[i]["debut"]
            prec_parle = i > 0 and bool(self.plans[i - 1]["voix"])
            for k, v in enumerate(p["voix"]):
                f = self.chemin(v["fichier"])
                rec = {"plan": p["id"], "fichier": v["fichier"], "locuteur": v.get("locuteur", ""),
                       "texte": v["texte"], "echo": bool(v["echo"]),
                       "silence_avant": float(p["silence_avant"]) if k == 0 else 0.0}
                if not f.exists():
                    self.journal["manquants"].append(f"voix {v['fichier']} ({p['id']})")
                    continue
                d = duree_media(f)
                if v["debut_dans_plan"] is not None:
                    debut = t0 + float(v["debut_dans_plan"])
                    if debut < fin_prec - 0.01:
                        self.avert(p["id"], f"la voix {v['fichier']} chevauche la précédente de "
                                            f"{fin_prec - debut:.2f} s", "décaler debut_dans_plan")
                else:
                    if k == 0 and p["transition_entree"] == "coupe" and prec_parle and not p["silence_avant"]:
                        debut = t0 - J_CUT                      # J-cut
                    else:
                        debut = t0 + AVANCE_VOIX
                    if k == 0 and p["silence_avant"]:
                        # silence voulu : exactement silence_avant après la réplique précédente
                        debut = max(t0 - J_CUT, fin_prec + float(p["silence_avant"]))
                    elif k == 0 and plan_prec == i - 1 and debut - fin_prec > SILENCE_MAX_REPLIQUES:
                        # réplique qui répond à la précédente : pas plus de 0,25 s de blanc (J-cut au besoin)
                        debut = max(t0 - J_CUT, fin_prec + 0.2)
                    debut = max(debut, fin_prec + 0.05)
                    if k == 0 and debut - (t0 + AVANCE_VOIX) > 0.3:
                        self.avert(p["id"], f"la voix précédente déborde : {v['fichier']} démarre "
                                            f"{debut - t0:.2f} s après le début du plan")
                rec.update({"debut": round(debut, 3), "fin": round(debut + d, 3), "duree": round(d, 3)})
                if rec["fin"] > self.fin_plans + 0.01:
                    self.avert(p["id"], f"la voix {v['fichier']} dépasse la coupe finale de "
                                        f"{rec['fin'] - self.fin_plans:.2f} s (coupée au noir)")
                fin_prec, plan_prec = rec["fin"], i
                placees.append(rec)
        return placees

    def sous_titres(self, voix: list[dict]) -> list[dict]:
        cache_f = self.build / "alignement_cache.json"
        cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
        evts = []
        for v in voix:
            self.log(f"alignement {v['fichier']}")
            al = aligner(self.chemin(v["fichier"]), v["texte"], cache)
            v["methode_synchro"] = al["methode"]
            mots = [(m, v["debut"] + a, v["debut"] + b) for m, a, b in al["mots"]]
            groupes, cur = [], []
            for j, (m, a, b) in enumerate(mots):
                cur.append((m, a, b))
                ponct = bool(re.search(r"[.,!?…;:]$", m))
                chars = sum(len(x[0]) for x in cur)
                suivant_long = j + 1 < len(mots) and chars + len(mots[j + 1][0]) > 15
                if len(cur) == 3 or ponct or suivant_long:
                    groupes.append(cur)
                    cur = []
            if cur:
                groupes.append(cur)
            for g, grp in enumerate(groupes):
                debut = grp[0][1]
                fin = grp[-1][2] + 0.2
                if g + 1 < len(groupes) and groupes[g + 1][0][1] - grp[-1][2] < 0.5:
                    fin = groupes[g + 1][0][1]
                evts.append({"voix": v["fichier"], "debut": debut, "fin": fin, "mots": [x[0] for x in grp]})
        cache_f.write_text(json.dumps(cache, ensure_ascii=False, indent=1))
        evts.sort(key=lambda e: e["debut"])
        for k in range(len(evts) - 1):                      # pas de chevauchement à l'écran
            evts[k]["fin"] = min(evts[k]["fin"], evts[k + 1]["debut"])
        gardes = []
        for e in evts:                                       # rien sur le noir ni sur la carte
            e["fin"] = min(e["fin"], self.fin_plans)
            if e["fin"] - e["debut"] > 0.04:
                gardes.append(e)
        return gardes

    # ---------------------------------------------------------------- son
    def _banque(self, categorie: str, graine: str, deja: set) -> Path | None:
        f = tirer_fichier(SFX / categorie, graine, deja)
        if f is None:
            self.journal["banques_vides"].add(f"assets/sfx/{categorie}")
        else:
            deja.add(f.name)
        return f

    def mixer(self, voix: list[dict]) -> Path | None:
        n = int(round(self.duree_totale * SR))
        bus_v, bus_m, bus_s = (np.zeros(n, np.float32) for _ in range(3))
        coupe = int(self.fin_plans * SR)

        def poser(bus, sig, t):
            a = int(round(t * SR))
            if a < 0:
                sig, a = sig[-a:], 0
            b = min(n, a + len(sig))
            if b > a:
                bus[a:b] += sig[: b - a]

        for v in voix:
            f = self.chemin(v["fichier"])
            g = VOIX_LUFS - mesure_lufs(f)["input_i"]
            filtre = "aecho=0.8:0.6:60|130:0.32|0.18" if v["echo"] else None
            sig = gain_db(lire_audio(f, filtre=filtre), g - (6.0 if v["echo"] else 0.0))
            v["gain_db"] = round(g, 1)
            poser(bus_v, sig, v["debut"])
        bus_v[coupe:] = 0.0

        # SFX automatiques + demandés
        deja: set = set()
        self.sfx_poses = []
        for i, p in enumerate(self.plans):
            t0 = self.tl[i]["debut"]
            demandes = list(p["sfx"])
            if p["transition_entree"] == "eclair":
                demandes.append({"categorie": "whoosh", "debut_abs": t0 - 0.12})
            for s in demandes:
                if s.get("fichier"):
                    f = (SFX / s["fichier"]) if not s["fichier"].startswith(("sfx/", "/")) else self.chemin(s["fichier"])
                    cat = Path(s["fichier"]).parent.name
                    if not f.exists():
                        self.journal["manquants"].append(f"sfx {s['fichier']} ({p['id']})")
                        continue
                else:
                    cat = s.get("categorie", "")
                    f = self._banque(cat, f"{p['id']}-{cat}-{len(deja)}", deja)
                    if f is None:
                        continue
                t = s.get("debut_abs", t0 + float(s.get("debut_dans_plan", 0.0)))
                gdb = float(s.get("gain_db", SFX_GAIN_DEFAUT.get(cat, -6.0)))
                poser(bus_s, gain_db(lire_audio(f), gdb), t)
                self.sfx_poses.append({"plan": p["id"], "fichier": str(f.relative_to(SFX.parent)), "t": round(t, 3)})
        fs = self.dec["fin"].get("sfx")
        if fs:
            f = self._banque(fs, "fin", deja)
            if f is not None:
                poser(bus_s, gain_db(lire_audio(f), SFX_GAIN_DEFAUT.get(fs, -3.0)), self.fin_plans)
                self.sfx_poses.append({"plan": "fin", "fichier": str(f.relative_to(SFX.parent)),
                                       "t": round(self.fin_plans, 3)})

        # Musique, avec ducking piloté par la piste voix (sidechain)
        self.musiques = []
        for k, m in enumerate(self.dec["musique"]):
            src = MUSIQUE / m["piste"]
            f = tirer_fichier(src, f"musique-{k}") if src.is_dir() else (src if src.exists() else None)
            if f is None:
                self.journal["banques_vides"].add(f"assets/musique/{m['piste']}")
                continue
            de = float(m["de"])
            a = min(float(m["a"]) if m.get("a") is not None else self.fin_plans, self.fin_plans)
            sig = gain_db(lire_audio(f), VOIX_LUFS - mesure_lufs(f)["input_i"])
            lg = int((a - de) * SR)
            if lg <= 0:
                continue
            sig = np.tile(sig, int(np.ceil(lg / max(1, len(sig)))))[:lg]
            fi, fo = int(0.3 * SR), int(0.06 * SR)
            sig[:fi] *= np.linspace(0, 1, min(fi, lg))[: len(sig[:fi])]
            sig[-fo:] *= np.linspace(1, 0, min(fo, lg))
            poser(bus_m, sig, de)
            self.musiques.append({"fichier": str(f.relative_to(MUSIQUE.parent)), "de": de, "a": a})
        if self.musiques:
            env = _activite_voix(bus_v)
            bus_m *= 10 ** ((MUSIQUE_SOUS_VOIX_DB + MUSIQUE_REMONTEE_DB * (1 - env)) / 20)
        bus_m[coupe:] = 0.0

        mix = bus_v + bus_m + bus_s
        if np.abs(mix).max() < 1e-4:
            self.journal["avertissements"].append("**son** — l'épisode n'a aucun son (ni voix, ni musique, ni SFX)")
            return None
        if self.musiques:  # piste musique seule, pour vérifier le ducking
            ecrire_wav(self.build / "bus_musique.wav", bus_m)
        # Mix final à -14 LUFS intégré, true peak -1 dBTP : gain linéaire mesuré,
        # limiteur seulement si le gain fait dépasser le true peak, puis vérification.
        brut = self.build / "mix_brut.wav"
        crete = float(np.abs(mix).max())
        mix = mix / max(1.0, crete)
        ecrire_wav(brut, mix)
        sortie = self.build / "mix.wav"
        m = mesure_lufs(brut)
        g = FINAL_LUFS - m["input_i"]
        for essai in range(3):
            limite = "" if m["input_tp"] + g <= FINAL_TP - 0.2 else \
                f",alimiter=limit={10 ** ((FINAL_TP - 1.0) / 20):.4f}:attack=1:release=60:level=disabled"
            run(["ffmpeg", "-v", "error", "-y", "-i", str(brut), "-af", f"volume={g:.2f}dB{limite}",
                 "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(sortie)])
            mf = mesure_lufs(sortie)
            if abs(mf["input_i"] - FINAL_LUFS) <= 0.3:
                break
            g += FINAL_LUFS - mf["input_i"]
        self.mix_mesure = {"lufs": mf["input_i"], "true_peak": mf["input_tp"], "limiteur": bool(limite)}
        return sortie

    # ---------------------------------------------------------- texte ASS
    def ecrire_ass(self, evts: list[dict]) -> Path:
        police = self.bible.get("police", "Anton")
        taille = int(self.bible.get("taille_sous_titres", 134))
        fichier_police = next((f for f in POLICES.glob("*.ttf")
                               if f.stem.lower().replace("-regular", "").replace("neue", " neue")
                               .replace(" ", "") == police.lower().replace(" ", "")), POLICES / "Anton-Regular.ttf")
        pil = ImageFont.truetype(str(fichier_police), taille)
        vert = ass_couleur(self.bible.get("couleur_mot_vert", "#39FF14"))
        styles, dialogues = [], []

        def modele(nom: str) -> tuple[list[str], list[str]]:
            lignes = (MODELES / nom).read_text(encoding="utf-8").splitlines()
            return ([l for l in lignes if l.startswith("Style:")], [l for l in lignes if l.startswith("Dialogue:")])

        st, _ = modele("sous_titres.ass")
        styles += [s.replace("{POLICE}", police).replace("{TAILLE}", str(taille)) for s in st]
        for e in evts:
            mots = [re.sub(r"[.,;:…]+$", "", m).upper() for m in e["mots"]]
            mots = [m for m in mots if m]
            largeur = pil.getlength(" ".join(mots)) * 1.0 + 20
            s = min(1.0, 820 / largeur)
            morceaux = []
            for brut in e["mots"]:
                morceaux.append("".join(f"{{\\c{vert}}}{x.upper()}{{\\c&HFFFFFF&}}" if v else x.upper()
                                        for x, v in parties_vertes(aff_brut(brut))))
            a, b = round(112 * s), round(100 * s)
            dialogues.append(f"Dialogue: 1,{ass_temps(e['debut'])},{ass_temps(e['fin'])},SousTitre,,0,0,0,,"
                             f"{{\\an5\\pos(540,1280)\\fscx{a}\\fscy{a}\\t(0,90,\\fscx{b}\\fscy{b})}}"
                             + " ".join(morceaux))
        vus = set()
        for i, p in enumerate(self.plans):
            ov = p["overlay"]
            if not ov:
                continue
            nom = {"score": "score.ass", "notification": "notification.ass", "horloge": "horloge.ass"}[ov["modele"]]
            st, dl = modele(nom)
            if nom not in vus:
                styles += st
                vus.add(nom)
            d0 = self.tl[i]["debut"] + float(ov.get("debut_dans_plan", 0.0))
            d1 = min(self.fin_plans, d0 + float(ov["duree"])) if ov.get("duree") else self.tl[i]["fin"]
            for l in dl:
                dialogues.append(l.replace("{DEBUT}", ass_temps(d0)).replace("{FIN}", ass_temps(d1))
                                 .replace("{TEXTE}", ov.get("texte", "")))
        st, dl = modele("carte_partie.ass")
        styles += st
        c0 = (self.f_fin + self.f_noir) / FPS
        for l in dl:
            dialogues.append(l.replace("{DEBUT}", ass_temps(c0)).replace("{FIN}", ass_temps(self.duree_totale))
                             .replace("{TEXTE}", self.dec["titre_carte"]))
        ass = self.overlays / f"P{self.n}.ass"
        ass.write_text(
            "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n"
            "ScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
            "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + "\n".join(styles) +
            "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
            + "\n".join(dialogues) + "\n", encoding="utf-8")
        return ass

    # ------------------------------------------------------- assemblage
    def assembler(self, ass: Path, mix: Path | None) -> Path:
        entrees, chaine = [], []
        for i, p in enumerate(self.plans):
            dec = self.journal["decisions"][p["id"]]
            if dec.get("eclair"):
                entrees.append(self.build / dec["eclair"])
                chaine.append(f"[{len(entrees) - 1}:v]setpts=PTS-STARTPTS")
            debut = dec["pre"] + (ECLAIR_DEMI if p["transition_entree"] == "eclair" else 0)
            fin = dec["pre"] + dec["N"] - (ECLAIR_DEMI if dec["post"] else 0)
            entrees.append(self.build / dec["segment"])
            chaine.append(f"[{len(entrees) - 1}:v]trim=start_frame={debut}:end_frame={fin},setpts=PTS-STARTPTS")
        noir = (self.f_noir + self.f_carte) / FPS
        fc = [f"{c}[v{k}]" for k, c in enumerate(chaine)]
        fc.append(f"color=c=black:s={W}x{H}:r={FPS}:d={noir:.4f},format=yuv420p[vfin]")
        fc.append("".join(f"[v{k}]" for k in range(len(chaine))) + f"[vfin]concat=n={len(chaine) + 1}:v=1:a=0[vc]")
        fc.append(f"[vc]ass={ass}:fontsdir={POLICES}[v]")
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for e in entrees:
            cmd += ["-i", str(e)]
        if mix:
            cmd += ["-i", str(mix)]
        final = self.export / f"P{self.n}_final.mp4"
        cmd += ["-filter_complex", ";".join(fc), "-map", "[v]"]
        if mix:
            cmd += ["-map", f"{len(entrees)}:a", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR)]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-r", str(FPS), "-t", f"{self.duree_totale:.4f}", "-movflags", "+faststart", str(final)]
        self.log("assemblage final")
        run(cmd)
        return final

    def ecrire_timeline(self, voix, evts, final):
        j = self.journal
        data = {
            "histoire": self.dec.get("histoire"), "partie": self.n, "final": str(final),
            "duree_totale": self.duree_totale, "fin_plans": self.fin_plans,
            "fin": self.dec["fin"],
            "plans": [{**{k: p[k] for k in ("id", "type", "transition_entree", "flashback", "vitesse",
                                            "silence_avant", "camera")},
                       "clip": p.get("clip"), "debut": t["debut"], "fin": t["fin"], "duree": t["fin"] - t["debut"],
                       "overlay": p["overlay"], "decision": j["decisions"][p["id"]],
                       "nb_voix": len(p["voix"]), "personnages": p.get("personnages")}
                      for p, t in zip(self.plans, self.tl)],
            "voix": voix, "sous_titres": evts, "sfx": getattr(self, "sfx_poses", []),
            "musique": getattr(self, "musiques", []),
            "manquants": j["manquants"], "avertissements": j["avertissements"],
            "erreurs_grammaire": j["erreurs_grammaire"], "banques_vides": sorted(j["banques_vides"]),
        }
        (self.build / "timeline.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def aff_brut(mot: str) -> str:
    """Mot tel qu'affiché (ponctuation de fin retirée) mais avec sa casse d'origine,
    pour savoir quelles parties sont vertes ; l'affichage est mis en MAJUSCULES ensuite."""
    return re.sub(r"[.,;:…]+$", "", mot)


def _flou_horizontal(img: np.ndarray, largeur: int) -> np.ndarray:
    """Flou de mouvement horizontal (moyenne glissante sur `largeur` pixels), bords répétés."""
    if largeur <= 1:
        return img
    g = largeur // 2
    pad = np.pad(img, ((0, 0), (g + 1, largeur - g), (0, 0)), mode="edge")
    c = np.cumsum(pad, axis=1, dtype=np.float32)
    out = (c[:, largeur:largeur + img.shape[1]] - c[:, :img.shape[1]]) / largeur
    return np.clip(out, 0, 255)


def _activite_voix(bus: np.ndarray) -> np.ndarray:
    """1 quand quelqu'un parle, 0 sinon ; attaque 60 ms, relâche 350 ms."""
    pas = SR // 100
    n = len(bus) // pas + 1
    b = np.pad(bus, (0, n * pas - len(bus)))
    rms = np.sqrt((b.reshape(n, pas) ** 2).mean(axis=1))
    cible = (20 * np.log10(rms + 1e-9) > -45).astype(np.float32)
    env = np.zeros(n, np.float32)
    att, rel = 1 - np.exp(-1 / 6), 1 - np.exp(-1 / 35)
    for k in range(1, n):
        c = att if cible[k] > env[k - 1] else rel
        env[k] = env[k - 1] + c * (cible[k] - env[k - 1])
    return np.repeat(env, pas)[: len(bus)]


def main():
    ap = argparse.ArgumentParser(description="Monte une partie depuis decoupage.json")
    ap.add_argument("histoire")
    ap.add_argument("partie", help="P1, P2…")
    ap.add_argument("--forcer", action="store_true", help="monter malgré les erreurs de grammaire")
    ap.add_argument("--sans-controle", action="store_true")
    a = ap.parse_args()
    m = Monteur(a.histoire, a.partie, a.forcer)
    final = m.monter()
    m.log(f"OK → {final}")
    if not a.sans_controle:
        subprocess.run([sys.executable, str(Path(__file__).with_name("controle_episode.py")),
                        a.histoire, a.partie], check=False)


if __name__ == "__main__":
    main()
