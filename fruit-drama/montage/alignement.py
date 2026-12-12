"""Synchro des sous-titres au mot près.

Toutes les voix viennent du son des clips Grok. Ordre des méthodes :
1. alignement forcé faster-whisper : transcription libre (timestamps par mot) appariée au texte
   connu du découpage ;
2. segmentation par énergie, seulement si le nombre de segments = le nombre de mots ;
3. sinon répartition proportionnelle, marquée « APPROX » dans le rapport.

« taux » = part des mots du texte que whisper a reconnus À L'IDENTIQUE. Un taux bas (< 85 %)
signale presque toujours un mot écorché par Grok : la voix est à régénérer.
"""
from __future__ import annotations

import difflib
import hashlib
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


_UNITES = ("zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze "
           "seize").split()
_DIZAINES = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def en_lettres(n: int) -> str:
    """Nombre en toutes lettres (français) : whisper écrit « 15 heures », Grok dit « quinze heures »."""
    if n < 17:
        return _UNITES[n]
    if n < 20:
        return "dix-" + _UNITES[n - 10]
    if n < 70:
        d, u = divmod(n, 10)
        return _DIZAINES[d] + ("" if u == 0 else " et un" if u == 1 else "-" + _UNITES[u])
    if n < 80:
        return "soixante" + (" et onze" if n == 71 else "-" + en_lettres(n - 60))
    if n < 100:
        return "quatre-vingts" if n == 80 else "quatre-vingt-" + en_lettres(n - 80)
    if n < 1000:
        c, r = divmod(n, 100)
        tete = "cent" if c == 1 else _UNITES[c] + " cent" + ("s" if r == 0 else "")
        return tete + ("" if r == 0 else " " + en_lettres(r))
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        tete = "mille" if m == 1 else en_lettres(m) + " mille"
        return tete + ("" if r == 0 else " " + en_lettres(r))
    return str(n)


def _sans_pluriel(m: str) -> str:
    """« gamin » / « gamins », « vingt » / « vingts » s'entendent pareil : le s ou x final ne compte pas."""
    return m[:-1] if len(m) > 3 and m[-1] in "sx" else m


def _parts(mot: str) -> list[str]:
    """Sous-mots normalisés : « Un-ZÉRO » → [un, zero] ; « 15h » → [quinze, h]."""
    res = []
    for x in re.split(r"[-'’\s]", mot):
        for y in re.findall(r"\d+|[a-z]+", normaliser_mot(x)):
            if y.isdigit():
                res += [_sans_pluriel(normaliser_mot(z)) for z in re.split(r"[-\s]", en_lettres(int(y))) if z]
            else:
                res.append(_sans_pluriel(y))
    return res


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


def transcrire(sig: np.ndarray) -> list[tuple[str, float, float]]:
    """Mots entendus (découpés en sous-mots normalisés) avec leurs temps, son à 16 kHz.
    Pas d'initial_prompt : sur un son sans parole, whisper recopierait le texte attendu
    et inventerait des temps (constaté sur les bips du test)."""
    segs, _ = _whisper().transcribe(sig, language="fr", beam_size=5, vad_filter=False,
                                    word_timestamps=True, condition_on_previous_text=False)
    return [(m, float(w.start), float(w.end)) for s in segs for w in (s.words or []) for m in _parts(w.word)]


def apparier(mots: list[str], reconnus: list[tuple[str, float, float]]):
    """Apparie les mots du texte aux mots entendus (sur des sous-mots : « Un-ZÉRO » ↔ « un zéro »).
    Renvoie (temps par mot ou None, taux de mots reconnus à l'identique, part de mots placés,
    mots non reconnus à l'identique)."""
    parts = [(k, m) for k, mot in enumerate(mots) for m in _parts(mot)]
    a = [m for _, m in parts]
    b = [m for m, _, _ in reconnus]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    t_parts: list[tuple[float, float] | None] = [None] * len(parts)
    exact = [False] * len(parts)
    for bloc in sm.get_matching_blocks():
        for k in range(bloc.size):
            t_parts[bloc.a + k] = reconnus[bloc.b + k][1:]
            exact[bloc.a + k] = True
    # mots mal reconnus mais proches (ex. « clou » pour « clown ») : placés (pour la synchro)
    # s'ils se ressemblent vraiment, sinon n'importe quel bruit (« bip bip ») passerait ;
    # ils ne comptent pas dans le taux
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "replace" and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                if difflib.SequenceMatcher(a=a[i1 + k], b=b[j1 + k]).ratio() >= 0.6:
                    t_parts[i1 + k] = reconnus[j1 + k][1:]
    temps: list[tuple[float, float] | None] = [None] * len(mots)
    ok = [True] * len(mots)
    for (k, _), t, e in zip(parts, t_parts, exact):
        ok[k] = ok[k] and e
        if t is not None:
            temps[k] = t if temps[k] is None else (min(temps[k][0], t[0]), max(temps[k][1], t[1]))
    n = max(1, len(mots))
    return temps, sum(ok) / n, sum(t is not None for t in temps) / n, [re.sub(r"[.,!?…;:]+$", "", m) for m, o in zip(mots, ok) if not o]


def _par_whisper(chemin: Path, mots: list[str]):
    sig = lire_audio(chemin, 16000)
    temps, taux, ratio, manquants = apparier(mots, transcrire(sig))
    if ratio < 0.7:
        return None, ratio, taux, manquants
    return _interpoler(temps, mots, len(sig) / 16000), ratio, taux, manquants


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
    """Renvoie {"mots": [[mot, debut, fin], ...], "methode": str, "taux": float}
    (temps relatifs au fichier voix)."""
    mots = mots_du_texte(texte)
    cle = "v4-" + hashlib.sha1(chemin.read_bytes() + texte.encode()).hexdigest()
    if cle in cache:
        return cache[cle]

    res = None
    temps, ratio, taux, manquants = _par_whisper(chemin, mots)
    if temps:
        temps = _recaler(temps, lire_audio(chemin, 16000), 16000)
        res = {"methode": f"whisper ({ratio:.0%} des mots placés)", "temps": temps}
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
    sortie = {"methode": res["methode"], "taux": round(taux, 3), "non_reconnus": manquants,
              "mots": [[m, round(d, 3), round(f, 3)] for m, (d, f) in zip(mots, res["temps"])]}
    cache[cle] = sortie
    return sortie


def pourcent(t: float) -> str:
    """Taux affiché arrondi vers le bas : 11/13 = 84,6 % s'affiche « 84 % », jamais « 85 % »."""
    return f"{int(t * 100 + 1e-9)} %"
