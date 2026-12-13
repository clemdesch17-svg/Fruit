"""Étape 2 — analyse de chaque clip.

    python3 tools/analyse.py episodes/<serie>_<ep> [--modele small|medium]

Pour chaque clip :
  - transcription faster-whisper (FR, word_timestamps=True) : mots + début/fin de parole ;
  - mouvement image par image (différence moyenne entre images 72×128 en gris) :
    début figé (entrée molle) et fin qui traîne → zone « vivante » ;
  - zoom lent de Grok : recherche de l'échelle qui explique le mieux l'image 0,2 s plus tard ;
  - pic de mouvement (où couper une action) ;
  - classement : dialogue / action / reaction.
→ work/analyse.json (mis en cache par clip : seul un clip modifié est ré-analysé)
"""
import os
import re
import subprocess
import sys

import numpy as np

import fd

PW, PH = 72, 128
HALLU = re.compile(r"sous-titr|amara|merci d'avoir regard|abonnez-vous|\bsrt\b", re.I)
_MODELE = {}
# la signature du cache change dès que le code d'analyse ou d'alignement change
VERSION = __import__("hashlib").md5(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f), "rb").read()
                                             for f in ("analyse.py", "script.py"))).hexdigest()[:8]


def modele(nom):
    if nom not in _MODELE:
        from faster_whisper import WhisperModel
        _MODELE[nom] = WhisperModel(nom, device="cpu", compute_type="int8")
    return _MODELE[nom]


def transcrire(wav, nom):
    audio = fd.wav_lire(wav).mean(1)[::3].astype(np.float32)  # 48 k → 16 k
    segs, _ = modele(nom).transcribe(audio, language="fr", word_timestamps=True,
                                     vad_filter=True, condition_on_previous_text=False)
    mots = []
    for s in segs:
        if HALLU.search(s.text) or s.no_speech_prob > 0.7:
            continue
        for w in s.words or []:
            t = w.word.strip()
            if mots and (t.strip("!?.,;:…") == "" or t[:1] in "'’-") and w.start - mots[-1]["fin"] < 0.15:  # « l 'argent » → « l'argent »
                mots[-1]["mot"] += t
                mots[-1]["fin"] = round(w.end, 3)
            elif t:
                mots.append({"mot": t, "debut": round(w.start, 3), "fin": round(w.end, 3),
                             "p": round(w.probability, 2)})
    return mots


def affiner(wav, mots):
    """Recale début/fin de chaque mot sur l'énergie réelle (whisper déborde souvent sur les pauses)."""
    a = fd.wav_lire(wav).mean(1)
    n = len(a) // 480  # trames de 10 ms
    if n == 0 or not mots:
        return mots
    env = 20 * np.log10(np.sqrt(np.mean(a[:n * 480].reshape(n, 480) ** 2, axis=1)) + 1e-9)
    thr = max(np.percentile(env, 10) + 10, env.max() - 32)
    actif = env > thr
    for m in mots:
        i0, i1 = int(m["debut"] * 100), int(m["fin"] * 100)
        w = np.where(actif[max(0, i0 - 8):min(n, i1 + 8)])[0] + max(0, i0 - 8)
        w = w[(w >= i0 - 8) & (w <= i1 + 8)]
        if len(w):
            d, f = max(w[0], i0 - 8) / 100, min(w[-1] + 2, i1 + 8) / 100
            m["debut"], m["fin"] = round(max(d, 0.0), 3), round(max(f, d + 0.05), 3)
    for x, y in zip(mots, mots[1:]):  # pas de chevauchement
        if y["debut"] < x["fin"]:
            x["fin"] = y["debut"] = round((x["fin"] + y["debut"]) / 2, 3)
    return mots


def images(src):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf",
                          f"fps={fd.FPS},scale={PW}:{PH}:flags=area,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, PH, PW).astype(np.float32)


def echelle(img, s):
    """Zoom centré de facteur s (s > 1 = on s'approche), bilinéaire."""
    ys = (np.arange(PH) - PH / 2 + 0.5) / s + PH / 2 - 0.5
    xs = (np.arange(PW) - PW / 2 + 0.5) / s + PW / 2 - 0.5
    y0 = np.clip(np.floor(ys).astype(int), 0, PH - 2)
    x0 = np.clip(np.floor(xs).astype(int), 0, PW - 2)
    fy = (ys - y0)[:, None]
    fx = (xs - x0)[None, :]
    a = img[y0][:, x0]
    b = img[y0][:, x0 + 1]
    c = img[y0 + 1][:, x0]
    d = img[y0 + 1][:, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def zooms(fr):
    """Liste de segments [debut, fin, vitesse] où la caméra zoome lentement (≈ 1-15 %/s)."""
    pas = 6  # 0,2 s
    m = 10  # on ignore les bords
    candidats = [0.97, 0.98, 0.99, 0.995, 1.0, 1.005, 1.01, 1.02, 1.03]
    vit = []
    for i in range(0, len(fr) - pas, 3):
        a, b = fr[i], fr[i + pas]
        err = [np.mean(np.abs(echelle(a, s)[m:-m, m:-m] - b[m:-m, m:-m])) for s in candidats]
        k = int(np.argmin(err))
        e1 = err[candidats.index(1.0)]
        v = np.log(candidats[k]) / (pas / fd.FPS) if err[k] < 0.92 * e1 else 0.0
        vit.append((i / fd.FPS, v))
    segs, cur = [], None
    for t, v in vit:
        lent = 0.02 <= abs(v) <= 0.2
        if lent and cur and np.sign(v) == np.sign(cur[2]):
            cur[1] = t + 0.2
        elif lent:
            cur = [t, t + 0.2, v]
            segs.append(cur)
        else:
            cur = None
    return [[round(float(a), 2), round(float(b), 2), round(float(v), 3)] for a, b, v in segs if b - a >= 1.0]


def mouvement(src):
    fr = images(src)
    d = np.r_[0, np.mean(np.abs(np.diff(fr, axis=0)), axis=(1, 2))]
    lisse = np.convolve(d, np.ones(5) / 5, mode="same")
    p90 = float(np.percentile(lisse, 90)) if len(lisse) else 0
    seuil = max(0.35, 0.3 * p90)
    vivant = np.where(lisse > seuil)[0]
    if len(vivant):
        a, b = float(vivant[0] / fd.FPS), float((vivant[-1] + 1) / fd.FPS)
    else:
        a, b = 0.0, 0.0
    pic = int(np.argmax(lisse)) / fd.FPS if len(lisse) else 0
    # mouvement par dixième de seconde (pour l'EDL et le rapport)
    par_dixieme = [round(float(np.mean(lisse[i:i + 3])), 2) for i in range(0, len(lisse), 3)]
    return {"vivant": [round(a, 2), round(b, 2)], "pic": round(pic, 2),
            "mouvement_moyen": round(float(np.mean(lisse)), 2), "mouvement_p90": round(p90, 2),
            "mouvement": par_dixieme, "zooms_lents": zooms(fr), "n_images": len(fr),
            "vignette": fr[len(fr) // 2][::4, ::4].round().astype(int).tolist()}


def rms_parole(wav, mots):
    a = fd.wav_lire(wav).mean(1)
    if not mots:
        return None
    parts = [a[int(m["debut"] * fd.SR):int(m["fin"] * fd.SR)] for m in mots]
    x = np.concatenate([p for p in parts if len(p)]) if any(len(p) for p in parts) else a
    return round(fd.db(np.sqrt(np.mean(x ** 2)) + 1e-9), 1)


def main(ep, nom_modele="small"):
    import script as scr
    probe = fd.lire(ep, "probe.json")
    sc = os.path.join(ep, "script.md")
    script_mots = scr.mots_script(scr.lire(sc)) if os.path.exists(sc) else []
    ancien = {}
    p = os.path.join(ep, "work", "analyse.json")
    if os.path.exists(p):
        ancien = {c["id"]: c for c in fd.lire(ep, "analyse.json")["clips"]}
    res = []
    for c in probe["clips"]:
        src = os.path.join(ep, "clips", c["fichier"])
        sc_sig = int(os.path.getmtime(sc)) if os.path.exists(sc) else 0
        sig = f"{VERSION}-{os.path.getsize(src)}-{int(os.path.getmtime(src))}-{nom_modele}-{sc_sig}"
        if ancien.get(c["id"], {}).get("sig") == sig:
            res.append(ancien[c["id"]])
            continue
        wav = os.path.join(ep, "work", "audio", c["id"] + ".wav")
        brut = affiner(wav, transcrire(wav, nom_modele))
        mots, score = scr.aligner(brut, script_mots)
        mv = mouvement(src)
        info = {"id": c["id"], "fichier": c["fichier"], "duree": c["duree"], "sig": sig, "mots": mots,
                "parole": [mots[0]["debut"], mots[-1]["fin"]] if mots else None,
                "voix_db": rms_parole(wav, mots), "entendu": " ".join(m["mot"] for m in brut),
                "accord_script": round(score, 2) if script_mots else None, **mv}
        if mots:
            info["type"] = "dialogue"
        elif mv["mouvement_p90"] > 4.0:
            info["type"] = "action"
        else:
            info["type"] = "reaction"
        res.append(info)
        txt = " ".join(m["mot"] for m in mots)[:70]
        z = f" zoom lent {info['zooms_lents']}" if info["zooms_lents"] else ""
        print(f"{c['id']:6} {info['type']:9} vivant {mv['vivant']} pic {mv['pic']:.1f}{z} | {txt}")
    fd.ecrire(ep, "analyse.json", {"modele": nom_modele, "clips": res})
    print("→ work/analyse.json écrit.")


if __name__ == "__main__":
    args = sys.argv[1:]
    nom = args[args.index("--modele") + 1] if "--modele" in args else "small"
    main(fd.ep_dir(args[0]), nom)
