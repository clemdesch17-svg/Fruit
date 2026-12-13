"""Étape 1 — inventaire des clips + audio 48 kHz stéréo.

    python3 tools/probe.py episodes/<serie>_<ep>

Lit clips/*.mp4 (ordre alphabétique = ordre de l'histoire), note durée/fps/résolution/audio,
extrait l'audio en WAV 48 kHz (débruité si serie.json → "debruiter": true).
La vidéo n'est PAS ré-encodée ici : la mise au format 1080×1920 / 30 i/s se fait une seule
fois, au rendu final (règle « un seul encodage »).
→ work/probe.json, work/audio/<clip>.wav
"""
import os
import sys

import numpy as np

import fd


def debruiter(a):
    """Profil de bruit = les 0,6 s les plus calmes du clip (fin muette en général)."""
    import noisereduce as nr
    mono = a.mean(1)
    win = int(0.6 * fd.SR)
    if len(mono) < 2 * win:
        return a
    rms = [np.sqrt(np.mean(mono[i:i + win] ** 2)) for i in range(0, len(mono) - win, win // 2)]
    i = int(np.argmin(rms)) * (win // 2)
    bruit = mono[i:i + win]
    out = np.stack([nr.reduce_noise(y=a[:, c], sr=fd.SR, y_noise=bruit, stationary=True,
                                    prop_decrease=0.85) for c in range(2)], 1)
    return out.astype(np.float32)


def main(ep):
    conf = fd.serie(ep)
    clips = sorted(f for f in os.listdir(os.path.join(ep, "clips")) if f.lower().endswith((".mp4", ".mov")))
    if not clips:
        sys.exit("Aucun clip dans clips/")
    os.makedirs(os.path.join(ep, "work", "audio"), exist_ok=True)
    inv = []
    for f in clips:
        src = os.path.join(ep, "clips", f)
        info = fd.ffprobe(src)
        v = next(s for s in info["streams"] if s["codec_type"] == "video")
        a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
        num, den = map(float, v["r_frame_rate"].split("/"))
        dur = float(info["format"]["duration"])
        cid = os.path.splitext(f)[0]
        wav = os.path.join(ep, "work", "audio", cid + ".wav")
        if a:
            audio = fd.wav_lire(src)
        else:
            audio = np.zeros((int(dur * fd.SR), 2), np.float32)
        if conf.get("debruiter") and a:
            audio = debruiter(audio)
        fd.wav_ecrire(wav, audio)
        inv.append({"id": cid, "fichier": f, "duree": round(dur, 3), "w": v["width"], "h": v["height"],
                    "fps": round(num / den, 3), "audio": bool(a),
                    "ratio_ok": abs(v["width"] / v["height"] - 9 / 16) < 0.02})
        print(f"{f:14} {dur:5.2f} s  {v['width']}x{v['height']}  {num/den:5.2f} i/s  audio={'oui' if a else 'NON'}")
    fd.ecrire(ep, "probe.json", {"clips": inv})
    total = sum(c["duree"] for c in inv)
    print(f"→ {len(inv)} clips, {total:.1f} s de rushes. work/probe.json écrit.")
    if len(inv) < 35:
        print(f"⚠ {len(inv)} clips : la cible pour ~90 s est 35-50 clips Grok courts (voir shotlist-grok).")


if __name__ == "__main__":
    main(fd.ep_dir(sys.argv[1]))
