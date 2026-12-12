"""Outils partagés par monte_episode.py et controle_episode.py.

Constantes de la grammaire, chemins, appels ffmpeg, lecture d'images et
d'audio en numpy, mesure du mouvement.
"""
from __future__ import annotations

import json
import random
import re
import subprocess
import unicodedata
from pathlib import Path

import numpy as np

# --- Chemins -----------------------------------------------------------------
RACINE = Path(__file__).resolve().parent.parent          # fruit-drama/
SERIES = RACINE / "series"
ASSETS = RACINE / "assets"
POLICES = ASSETS / "polices"
MODELES = ASSETS / "modeles"
SFX = ASSETS / "sfx"
MUSIQUE = ASSETS / "musique"

# --- Format de sortie ----------------------------------------------------------
W, H, FPS = 1080, 1920, 30
SR = 48000                       # fréquence audio de travail

# --- Grammaire (brief §4 et §5) ---------------------------------------------------
TYPES = {
    "ensemble", "gros_plan_extreme", "gros_plan", "insert", "plongee_pov",
    "face_a_face", "contre_plongee", "plan_moyen", "par_dessus_epaule",
}
TRANSITIONS = {"coupe", "eclair", "flash_blanc", "noir"}
CAMERAS = {"auto", "push_in", "fixe"}
OVERLAYS = {"score", "notification", "horloge"}

DUREE_MIN, DUREE_MAX, DUREE_MAX_FINAL = 1.5, 3.5, 4.0
MOYENNE_MIN, MOYENNE_MAX = 2.0, 2.5
JETER_DEBUT = 0.3                # s jetées au début d'un clip Grok
JETER_FIN = 0.3                  # s évitées à la fin
AVANCE_VOIX = 0.15               # la voix démarre 0,15 s après le in
J_CUT = 0.2                      # la voix du plan suivant démarre 0,2 s avant la coupe
SILENCE_MAX_REPLIQUES = 0.25
ECLAIR_IMAGES = 10               # 8 à 12 images à 30 i/s
ECLAIR_DEMI = ECLAIR_IMAGES // 2
ECLAIR_POST = 10                 # images de A à lire après la coupe (speed ramp)
FLASH_IMAGES = 3
PUSH_IN = 0.06                   # 100 % -> 106 %
SEUIL_IMMOBILE = 1.2             # mouvement moyen (0-255, image 90x160) sous lequel on ajoute un push-in

VOIX_LUFS = -16.0
MUSIQUE_SOUS_VOIX_DB = -18.0
MUSIQUE_REMONTEE_DB = 6.0
FINAL_LUFS, FINAL_TP = -14.0, -1.0

VERT = "#39FF14"


def run(cmd: list[str], entree: bytes | None = None) -> subprocess.CompletedProcess:
    """Lance une commande ; lève une erreur lisible si elle échoue."""
    p = subprocess.run(cmd, input=entree, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(
            f"Commande en échec ({p.returncode}) : {' '.join(map(str, cmd))[:400]}\n"
            + p.stderr.decode(errors="replace")[-1500:]
        )
    return p


def duree_media(chemin: Path) -> float:
    p = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(chemin)])
    return float(p.stdout.decode().strip())


def nb_images(chemin: Path) -> int:
    p = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
             "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(chemin)])
    return int(p.stdout.decode().strip())


def lire_images(chemin: Path, largeur: int, hauteur: int, fps: float | None = None,
                gris: bool = False, filtre: str | None = None) -> np.ndarray:
    """Décode une vidéo en tableau numpy (n, h, w[, 3])."""
    vf = []
    if filtre:
        vf.append(filtre)
    if fps:
        vf.append(f"fps={fps}")
    vf.append(f"scale={largeur}:{hauteur}:flags=area")
    fmt = "gray" if gris else "rgb24"
    p = run(["ffmpeg", "-v", "error", "-i", str(chemin), "-vf", ",".join(vf),
             "-f", "rawvideo", "-pix_fmt", fmt, "-"])
    c = 1 if gris else 3
    a = np.frombuffer(p.stdout, np.uint8)
    n = a.size // (largeur * hauteur * c)
    a = a[: n * largeur * hauteur * c]
    return a.reshape((n, hauteur, largeur) if gris else (n, hauteur, largeur, 3))


def courbe_mouvement(chemin: Path, fps: int = 10) -> tuple[np.ndarray, float]:
    """Différence moyenne entre images successives (90x160, gris), une valeur par pas de 1/fps s."""
    im = lire_images(chemin, 90, 160, fps=fps, gris=True).astype(np.float32)
    if len(im) < 2:
        return np.zeros(1, np.float32), 1.0 / fps
    d = np.abs(np.diff(im, axis=0)).mean(axis=(1, 2))
    return d, 1.0 / fps


def lire_audio(chemin: Path, sr: int = SR, filtre: str | None = None) -> np.ndarray:
    """Décode un fichier audio en mono float32."""
    cmd = ["ffmpeg", "-v", "error", "-i", str(chemin)]
    if filtre:
        cmd += ["-af", filtre]
    cmd += ["-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(run(cmd).stdout, np.float32).copy()


def ecrire_wav(chemin: Path, signal: np.ndarray, sr: int = SR) -> None:
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1",
         "-i", "-", "-c:a", "pcm_s16le", str(chemin)],
        entree=np.clip(signal, -1, 1).astype(np.float32).tobytes())


def mesure_lufs(chemin: Path) -> dict:
    """Mesure EBU R128 (loudnorm, première passe) : input_i, input_tp, input_lra, input_thresh."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(chemin), "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True)
    txt = p.stderr.decode(errors="replace")
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", txt, re.S)
    if not m:
        raise RuntimeError(f"Mesure de loudness impossible : {chemin}")
    return {k: float(v) for k, v in json.loads(m.group(0)).items()
            if k.startswith(("input", "target_offset"))}


def gain_db(signal: np.ndarray, db: float) -> np.ndarray:
    return signal * (10 ** (db / 20))


def normaliser_mot(m: str) -> str:
    m = unicodedata.normalize("NFD", m.lower())
    m = "".join(c for c in m if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", m)


def parties_vertes(mot: str) -> list[tuple[str, bool]]:
    """Découpe un mot sur - et ' et dit quelles parties sont en MAJUSCULES
    (« Un-ZÉRO » → [("Un", False), ("-", False), ("ZÉRO", True)]). Les lettres seules ne comptent pas."""
    res = []
    for x in re.split(r"([-'’])", mot):
        if not x:
            continue
        lettres = [c for c in x if c.isalpha()]
        res.append((x, len(lettres) >= 2 and all(c.isupper() for c in lettres)))
    return res


def mot_est_vert(mot: str) -> bool:
    """Mot (ou partie de mot composé) écrit en MAJUSCULES par le créatif."""
    return any(v for _, v in parties_vertes(mot))


def tirer_fichier(dossier: Path, graine: str, exclus: set[str] | None = None) -> Path | None:
    """Fichier audio au hasard dans un dossier de banque (reproductible, évite les répétitions)."""
    if not dossier.is_dir():
        return None
    fichiers = sorted(f for f in dossier.iterdir()
                      if f.suffix.lower() in {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac"})
    if not fichiers:
        return None
    libres = [f for f in fichiers if not exclus or f.name not in exclus] or fichiers
    return random.Random(graine).choice(libres)


def ffmpeg_vers_x264(sortie: Path, crf: int = 14, preset: str = "veryfast") -> list[str]:
    return ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-an", str(sortie)]
