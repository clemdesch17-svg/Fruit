"""Enlève le bruit de fond (bourdonnement / nappe grave) que Grok Imagine ajoute sous les voix.
Profil de bruit = la fin du clip (après la réplique, silence attendu), réduction spectrale stationnaire."""
import os, subprocess, sys
import numpy as np
import noisereduce as nr
from scipy.io import wavfile

SR = 48000

def debruiter(clip, dossier_sortie, prop=0.85, fin_bruit=1.6):
    os.makedirs(dossier_sortie, exist_ok=True)
    sortie = os.path.join(dossier_sortie, os.path.basename(clip))
    if os.path.exists(sortie) and os.path.getmtime(sortie) > os.path.getmtime(clip):
        return sortie
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", clip, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    bruit = a[-int(fin_bruit * SR):-int(0.1 * SR)]
    propre = nr.reduce_noise(y=a, sr=SR, y_noise=bruit, stationary=True, prop_decrease=prop, n_fft=2048)
    wav = sortie + ".wav"
    wavfile.write(wav, SR, (np.clip(propre, -1, 1) * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", sortie], check=True)
    os.remove(wav)
    return sortie

if __name__ == "__main__":
    for c in sys.argv[2:]:
        print(debruiter(c, sys.argv[1]))
