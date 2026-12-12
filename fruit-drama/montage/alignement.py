"""Synchro des sous-titres au mot près.

Ordre des méthodes :
1. timestamps ElevenLabs (fichier <voix>.timestamps.json à côté de la voix, si présent) ;
2. alignement faster-whisper (timestamps par mot, transcription libre appariée au texte connu) ;
3. segmentation par énergie, seulement si le nombre de segments = le nombre de mots ;
4. sinon répartition proportionnelle, marquée « APPROX » dans le rapport.
"""
from __future__ import annotations

import difflib
import hashlib
import json
import re
from pathlib import Path

import numpy as np

from commun import lire_audio, normaliser_mot

_MODELE = None


def _whisper():
    global _MODELE
    if _MODELE is None:
        from faster_whisper import WhisperModel
        _MODELE = WhisperModel("medium", device="cpu", compute_type="int8")
    return _MODELE


def _parts(mot: str) -> list[str]:
    return [n for n in (normaliser_mot(x) for x in re.split(r"[-'’]", mot)) if n]


def mots_du_texte(texte: str) -> list[str]:
    return [m for m in texte.split() if normaliser_mot(m)]


def zone_active(sig: np.ndarray, sr: int, seuil_db: float = -35) -> list[tuple[float, float]]:
    """Segments non silencieux (fenêtres de 10 ms, trous de 60 ms minimum)."""
    pas = sr // 100
    n = len(sig) // pas
    if n == 0:
        return []
    rms = np.sqrt((sig[: n * pas].reshape(n, pas) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    actif = db > seuil_db
    segs, debut, trou = [], None, 0
    for i, a in enumerate(actif):
        if a:
            if debut is None:
                debut = i
            trou = 0
            fin = i
        elif debut is not None:
            trou += 1
            if trou >= 6:
                segs.append((debut / 100, (fin + 1) / 100))
                debut, trou = None, 0
    if debut is not None:
        segs.append((debut / 100, (fin + 1) / 100))
    return segs


def _recaler(temps, sig, sr, seuil_db=-35):
    """whisper étire les mots sur les silences (début à 0, fin pendant la pause qui suit) :
    on rogne chaque mot sur le son réellement actif (fenêtres de 10 ms), sans le réduire sous 60 ms."""
    pas = sr // 100
    n = len(sig) // pas
    if n == 0:
        return temps
    rms = np.sqrt((sig[: n * pas].reshape(n, pas) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    # seuil adaptatif : 10 dB au-dessus du bruit de fond (pauses), jamais sous seuil_db
    actif = db > max(seuil_db, float(np.percentile(db, 10)) + 10)
    res = []
    for d, f in temps:
        a, b = int(d * 100), min(n, int(np.ceil(f * 100)))
        while a < b - 6 and not actif[a]:
            a += 1
        while b > a + 6 and not actif[b - 1]:
            b -= 1
        res.append((a / 100, b / 100))
    return res


def _par_whisper(chemin: Path, mots: list[str]) -> tuple[list[tuple[float, float]] | None, float]:
    sig = lire_audio(chemin, 16000)
    # Pas d'initial_prompt : sur un son sans parole, whisper recopierait le texte attendu
    # et inventerait des temps (constaté sur les bips du test).
    segs, _ = _whisper().transcribe(sig, language="fr", beam_size=5, vad_filter=False,
                                    word_timestamps=True, condition_on_previous_text=False)
    # appariement sur des sous-mots : « Un-ZÉRO » ↔ « un zéro », « Deux-deux » ↔ « deux deux »
    reconnus = [(m, w.start, w.end) for s in segs for w in (s.words or []) for m in _parts(w.word)]
    parts = [(k, m) for k, mot in enumerate(mots) for m in _parts(mot)]
    a = [m for _, m in parts]
    b = [m for m, _, _ in reconnus]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    t_parts: list[tuple[float, float] | None] = [None] * len(parts)
    for bloc in sm.get_matching_blocks():
        for k in range(bloc.size):
            t_parts[bloc.a + k] = reconnus[bloc.b + k][1:]
    # mots mal reconnus mais proches (ex. « clou » pour « clown ») : appariés seulement
    # s'ils se ressemblent vraiment, sinon n'importe quel bruit (« bip bip ») passerait
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "replace" and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                if difflib.SequenceMatcher(a=a[i1 + k], b=b[j1 + k]).ratio() >= 0.6:
                    t_parts[i1 + k] = reconnus[j1 + k][1:]
    temps: list[tuple[float, float] | None] = [None] * len(mots)
    for (k, _), t in zip(parts, t_parts):
        if t is not None:
            temps[k] = t if temps[k] is None else (min(temps[k][0], t[0]), max(temps[k][1], t[1]))
    ratio = sum(t is not None for t in temps) / max(1, len(mots))
    if ratio < 0.7:
        return None, ratio
    return _interpoler(temps, mots, len(sig) / 16000), ratio


def _interpoler(temps, mots, duree):
    """Complète les mots sans temps entre leurs voisins, au prorata du nombre de lettres."""
    n = len(mots)
    res = list(temps)
    i = 0
    while i < n:
        if res[i] is not None:
            i += 1
            continue
        j = i
        while j < n and res[j] is None:
            j += 1
        g = res[i - 1][1] if i > 0 else 0.0
        d = res[j][0] if j < n else duree
        poids = [max(1, len(normaliser_mot(m))) for m in mots[i:j]]
        t = g
        for k, p in enumerate(poids):
            dt = (d - g) * p / sum(poids)
            res[i + k] = (t, t + dt)
            t += dt
        i = j
    return res


def aligner(chemin: Path, texte: str, cache: dict) -> dict:
    """Renvoie {"mots": [[mot, debut, fin], ...], "methode": str} (temps relatifs au fichier voix)."""
    mots = mots_du_texte(texte)
    cle = hashlib.sha1(chemin.read_bytes() + texte.encode()).hexdigest()
    if cle in cache:
        return cache[cle]

    res = None
    ts = chemin.with_suffix(".timestamps.json")
    if ts.exists():  # format ElevenLabs « with-timestamps » : caractères + temps
        res = _depuis_elevenlabs(json.loads(ts.read_text()), mots)
    if res is None:
        temps, ratio = _par_whisper(chemin, mots)
        if temps:
            temps = _recaler(temps, lire_audio(chemin, 16000), 16000)
            res = {"methode": f"whisper ({ratio:.0%} des mots reconnus)", "temps": temps}
    if res is None:
        sig = lire_audio(chemin, 16000)
        segs = zone_active(sig, 16000)
        if len(segs) == len(mots):
            res = {"methode": "energie (1 segment par mot)", "temps": segs}
        else:
            zone = (segs[0][0], segs[-1][1]) if segs else (0.0, len(sig) / 16000)
            t = _interpoler([None] * len(mots), mots, zone[1] - zone[0])
            res = {"methode": "APPROX (répartition proportionnelle)",
                   "temps": [(a + zone[0], b + zone[0]) for a, b in t]}
    sortie = {"methode": res["methode"],
              "mots": [[m, round(d, 3), round(f, 3)] for m, (d, f) in zip(mots, res["temps"])]}
    cache[cle] = sortie
    return sortie


def _depuis_elevenlabs(data: dict, mots: list[str]):
    al = data.get("alignment") or data.get("normalized_alignment") or data
    car = al.get("characters")
    deb = al.get("character_start_times_seconds")
    fin = al.get("character_end_times_seconds")
    if not (car and deb and fin):
        return None
    # les balises d'émotion [excited] sont dans les caractères : on les masque, et on cherche
    # sans tenir compte de la casse (« BUT » dans la voix, « But » dans les sous-titres)
    texte, dedans = [], False
    for c in car:
        if c == "[":
            dedans = True
        texte.append(" " if dedans else c.lower())
        if c == "]":
            dedans = False
    texte = "".join(texte)
    temps, i = [], 0
    for m in mots:
        m = m.lower().strip(".,!?…;:")
        k = texte.find(m, i)
        if k < 0 or not m:
            return None
        temps.append((deb[k], fin[k + len(m) - 1]))
        i = k + len(m)
    return {"methode": "timestamps ElevenLabs", "temps": temps}
