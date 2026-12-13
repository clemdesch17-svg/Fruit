"""Étape 4 — son : voix montées (J/L-cuts) + lit sonore continu + bruitages, −14 LUFS.

    python3 tools/sound.py episodes/<serie>_<ep>

- Voix : chaque segment son de l'EDL est pris dans work/audio/<clip>.wav, égalisé (même niveau
  de parole d'un clip à l'autre, ±10 dB max), fondu 15 ms à chaque bout pour éviter les clics.
- Lit sonore : ambiance (assets/ambiances) + musique (assets/music), en boucle sur toute la
  vidéo ; la musique est baissée sous les voix (ducking calculé depuis les mots : attaque 80 ms,
  relâche 300 ms) et remonte entre les répliques.
- Bruitages : EDL sfx[] → assets/sfx/<type>*.wav (whoosh discret, impacts…).
- Loudness : loudnorm 2 passes → −14 LUFS intégrés, true peak ≤ −1 dB.
Choix par série (serie.json) : "musique": "fichier.mp3" ou "tension" (préfixe), "ambiance": "stade".
→ work/mix.wav
"""
import json
import os
import re
import sys

import numpy as np

import fd
from edl import timeline


def choisir(dossier, voeu):
    fs = fd.fichiers(dossier)
    if voeu:
        fs = [f for f in fs if os.path.basename(f).lower().startswith(str(voeu).lower())] or fs
    return fs[0] if fs else None


def boucle(a, n):
    if len(a) == 0:
        return np.zeros((n, 2), np.float32)
    reps = int(np.ceil(n / len(a)))
    out = np.concatenate([a] * reps)[:n]
    return out


def rms_db(a):
    return fd.db(np.sqrt(np.mean(a ** 2)) + 1e-9) if len(a) else -120


def fondu(a, f):
    n = min(int(f * fd.SR), len(a) // 2)
    if n > 0:
        r = np.linspace(0, 1, n, dtype=np.float32)[:, None]
        a[:n] *= r
        a[-n:] *= r[::-1]
    return a


def enveloppe(masque, att=0.08, rel=0.30):
    """Lisse un masque 0/1 (1 = voix) : monte en `att` s, redescend en `rel` s (pas 10 ms)."""
    out = np.zeros_like(masque)
    a, r, v = 0.01 / att, 0.01 / rel, 0.0
    for i, m in enumerate(masque):
        v = min(m, v + a) if m > v else max(m, v - r)
        out[i] = v
    return out


def main(ep):
    conf = fd.serie(ep)
    R = conf["regles"]
    edl = fd.lire(ep, "edl.json")
    _, total = timeline(edl)
    N = int(round(total * fd.SR))
    voix = np.zeros((N, 2), np.float32)
    autres = np.zeros((N, 2), np.float32)  # son natif des plans sans parole (action/réaction)
    cache, masque = {}, np.zeros(int(total * 100) + 1, np.float32)
    notes = []

    for seg in edl["audio"]:
        if seg["clip"] not in cache:
            cache[seg["clip"]] = fd.wav_lire(os.path.join(ep, "work", "audio", seg["clip"] + ".wav"))
        src = cache[seg["clip"]]
        a = src[int(seg["s_in"] * fd.SR):int(seg["s_out"] * fd.SR)].copy()
        t0 = int(round(seg["t"] * fd.SR))
        if t0 < 0:
            a, t0 = a[-t0:], 0
        a = a[:max(0, N - t0)]
        if seg["mots"]:
            parole = np.concatenate([src[int(m["debut"] * fd.SR):int(m["fin"] * fd.SR)] for m in seg["mots"]] or [a])
            g = np.clip(R["voix_dbfs"] - rms_db(parole), -10, 10)
            a *= fd.gain(g)
            for m in seg["mots"]:
                x0 = seg["t"] + m["debut"] - seg["s_in"]
                x1 = seg["t"] + m["fin"] - seg["s_in"]
                masque[max(0, int(x0 * 100) - 3):max(0, int(x1 * 100) + 3)] = 1
            cible = voix
        else:
            a *= fd.gain(-4)
            cible = autres
        fondu(a, R["fondu_audio"])
        cible[t0:t0 + len(a)] += a

    env = np.interp(np.arange(N) / fd.SR * 100, np.arange(len(masque)), enveloppe(masque))[:, None]
    lit = np.zeros((N, 2), np.float32)
    mus = choisir(os.path.join(fd.ASSETS, "music"), conf.get("musique"))
    amb = choisir(os.path.join(fd.ASSETS, "ambiances"), conf.get("ambiance"))
    if mus:
        m = boucle(fd.wav_lire(mus), N)
        m *= fd.gain(-rms_db(m))  # → 0 dBFS RMS, puis gain ducké
        hi, lo = fd.gain(R["musique_entre"]), fd.gain(R["musique_sous_voix"])
        lit += m * (hi + (lo - hi) * env)
        fondu(lit, 0.5)
        notes.append(f"musique : {os.path.basename(mus)}")
    else:
        notes.append("⚠ pas de musique (dépose un fichier dans assets/music/)")
    if amb:
        a = boucle(fd.wav_lire(amb), N)
        lit += a * fd.gain(R["ambiance"] - rms_db(a))
        notes.append(f"ambiance : {os.path.basename(amb)}")
    else:
        notes.append("⚠ pas d'ambiance (dépose un fichier dans assets/ambiances/)")

    sfx = np.zeros((N, 2), np.float32)
    manquants = set()
    for s in edl["sfx"]:
        f = choisir(os.path.join(fd.ASSETS, "sfx"), s["type"])
        if not f or not os.path.basename(f).lower().startswith(s["type"].lower()):
            manquants.add(s["type"])
            continue
        a = fd.wav_lire(f)
        niveau = R["whoosh"] if s["type"].startswith("whoosh") else R["sfx"]
        a *= fd.gain(niveau - fd.db(np.abs(a).max() + 1e-9) + 6)  # crête ≈ niveau + 6 dB
        t0 = int(max(0, s["t"] - (0.15 if s["type"].startswith("whoosh") else 0)) * fd.SR)
        a = a[:max(0, N - t0)]
        sfx[t0:t0 + len(a)] += fondu(a, 0.005)
    if manquants:
        notes.append(f"⚠ bruitages manquants dans assets/sfx/ : {', '.join(sorted(manquants))}")

    mix = voix + autres + lit + sfx
    brut = os.path.join(ep, "work", "mix_brut.wav")
    fd.wav_ecrire(brut, mix)
    # loudnorm 2 passes
    r = fd.run(["ffmpeg", "-hide_banner", "-i", brut, "-af",
                f"loudnorm=I={R['lufs']}:TP={R['true_peak']}:LRA=11:print_format=json", "-f", "null", "-"])
    mes = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
    out = os.path.join(ep, "work", "mix.wav")
    fd.run(["ffmpeg", "-y", "-v", "error", "-i", brut, "-af",
            f"loudnorm=I={R['lufs']}:TP={R['true_peak']}:LRA=11:measured_I={mes['input_i']}:"
            f"measured_TP={mes['input_tp']}:measured_LRA={mes['input_lra']}:measured_thresh={mes['input_thresh']}:"
            f"offset={mes['target_offset']}:linear=true", "-ar", str(fd.SR), "-c:a", "pcm_s24le", out])
    fd.ecrire(ep, "son.json", {"notes": notes, "duree": total, "loudnorm_entree": mes})
    print("\n".join(notes))
    print(f"→ work/mix.wav ({total:.1f} s)")


if __name__ == "__main__":
    main(fd.ep_dir(sys.argv[1]))
