"""Outils communs de la chaîne de montage « fluide » (tools/*.py).

Chaque étape lit/écrit dans episodes/<serie>_<ep>/work/ et out/ : on peut relancer
n'importe quelle étape seule. Aucune image ni voix n'est fabriquée ici : on ne fait
que couper, mixer et sous-titrer les clips Grok de l'utilisateur.
"""
import json
import os
import subprocess
import sys

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # fruit-drama/
ASSETS = os.environ.get("FD_ASSETS", os.path.join(RACINE, "assets"))  # surcharge possible pour les tests
FPS = 30
W, H = 1080, 1920
SR = 48000

# Règles §2 (modifiables par serie.json → "regles")
REGLES = {
    "marge_avant": 0.15,        # entrée avant le 1er mot (0,10-0,20)
    "marge_apres": 0.15,        # sortie après le dernier mot (0,10-0,20)
    "trou_coupe": 0.35,         # silence interne au-delà duquel on coupe dans la réplique
    "plan_max": 4.0,            # aucun plan > 4 s
    "plan_min": 0.4,            # plus court = plan invisible
    "plan_cible_dialogue": 3.2, # au-delà, on découpe la réplique sur 2 plans
    "reaction_min": 0.6, "reaction_max": 1.8,
    "action_min": 0.3, "action_max": 1.2,
    "jl": 0.2,                  # décalage son/image des J/L-cuts
    "punch": 1.15, "punch_y": 0.42, "punch_intervalle": 15.0,
    "fondu_audio": 0.015,
    "lufs": -14.0, "true_peak": -1.5,  # -1,5 : marge pour l'encodage AAC (cible finale ≤ -1)
    "voix_dbfs": -18.0,         # niveau RMS visé pour la parole avant loudnorm
    "musique_entre": -28.0,     # musique entre les répliques (dBFS RMS)
    "musique_sous_voix": -40.0, # ≈ -22 dB sous la voix
    "ambiance": -36.0,
    "sfx": -16.0, "whoosh": -26.0,
}


def ep_dir(arg):
    d = os.path.abspath(arg)
    if not os.path.isdir(os.path.join(d, "clips")):
        sys.exit(f"Pas de dossier clips/ dans {d}")
    for s in ("work", "out"):
        os.makedirs(os.path.join(d, s), exist_ok=True)
    return d


def serie(ep):
    """serie.json : episodes/<serie>/serie.json, puis surcharge par <episode>/serie.json."""
    nom = os.path.basename(ep).rsplit("_", 1)[0]
    conf = {}
    for p in (os.path.join(os.path.dirname(ep), nom, "serie.json"), os.path.join(ep, "serie.json")):
        if os.path.exists(p):
            conf.update(json.load(open(p)))
    conf["regles"] = {**REGLES, **conf.get("regles", {})}
    return conf


def lire(ep, nom):
    p = os.path.join(ep, "work", nom)
    if not os.path.exists(p):
        sys.exit(f"{nom} manquant : lance d'abord l'étape précédente")
    return json.load(open(p))


def ecrire(ep, nom, data):
    p = os.path.join(ep, "work", nom)
    json.dump(data, open(p, "w"), ensure_ascii=False, indent=1)
    return p


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"Échec : {' '.join(cmd[:6])}…\n{r.stderr[-2000:]}")
    return r


def ffprobe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate,channels",
             "-of", "json", path])
    return json.loads(r.stdout)


def wav_lire(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2",
                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def wav_ecrire(path, a):
    a = np.ascontiguousarray(a, np.float32)
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR),
                        "-i", "-", "-c:a", "pcm_f32le", path], input=a.tobytes(), capture_output=True)
    if p.returncode:
        sys.exit(p.stderr.decode()[-1000:])


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def gain(dbv):
    return 10 ** (dbv / 20)


def q(t):
    """Arrondi à l'image (1/30 s)."""
    return round(round(t * FPS) / FPS, 4)


def fichiers(dossier, exts=(".wav", ".mp3", ".m4a", ".ogg", ".flac")):
    if not os.path.isdir(dossier):
        return []
    return sorted(os.path.join(dossier, f) for f in os.listdir(dossier) if f.lower().endswith(exts))
