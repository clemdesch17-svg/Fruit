"""Étape 6 — rendu final : un seul encodage H.264 (veryfast, crf 18) + AAC 192k.

    python3 tools/render.py episodes/<serie>_<ep>

Chaque plan de work/edl.json est lu directement dans le clip d'origine (entrée précise à
l'image), mis au format 1080×1920 / 30 i/s (lanczos, recadrage centré), punch-in éventuel
(recadrage sec 110-120 %, jamais animé), puis concaténé ; sous-titres work/subs.ass brûlés ;
son = work/mix.wav. Pas de filtre, pas d'effet.
→ out/final.mp4
"""
import os
import sys

import fd
from edl import timeline


def main(ep):
    conf = fd.serie(ep)
    R = conf["regles"]
    edl = fd.lire(ep, "edl.json")
    _, total = timeline(edl)
    probe = {c["id"]: c for c in fd.lire(ep, "probe.json")["clips"]}
    entrees, filtres, labels = [], [], []
    for k, p in enumerate(edl["plans"]):
        src = os.path.join(ep, "clips", probe[p["clip"]]["fichier"])
        n_img = max(1, round(p["duree"] * fd.FPS))
        entrees += ["-ss", f"{max(0.0, p['v_in']):.3f}", "-t", f"{p['duree'] + 0.5:.3f}", "-i", src]
        f = (f"[{k}:v]fps={fd.FPS},scale={fd.W}:{fd.H}:force_original_aspect_ratio=increase:flags=lanczos,"
             f"crop={fd.W}:{fd.H}")
        s = float(p.get("punch", 1.0))
        if s > 1.0:
            cw, ch = int(fd.W / s) // 2 * 2, int(fd.H / s) // 2 * 2
            py = float(p.get("punch_y", R["punch_y"]))
            y = int(min(max(0, fd.H * py - ch / 2), fd.H - ch))
            f += f",crop={cw}:{ch}:{(fd.W - cw) // 2}:{y},scale={fd.W}:{fd.H}:flags=lanczos"
        # tpad : si le clip finit avant la fin du plan, on tient la dernière image (signalé par qa)
        f += f",setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n_img},setpts=PTS-STARTPTS[v{k}]"
        filtres.append(f)
        labels.append(f"[v{k}]")
    ass = os.path.join(ep, "work", "subs.ass").replace(":", r"\:")
    polices = os.path.join(fd.ASSETS, "fonts").replace(":", r"\:")
    filtres.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0,subtitles='{ass}':fontsdir='{polices}'[v]")
    graphe = os.path.join(ep, "work", "graphe.txt")
    open(graphe, "w").write(";\n".join(filtres))
    mix = os.path.join(ep, "work", "mix.wav")
    out = os.path.join(ep, "out", "final.mp4")
    n = len(entrees) // 6
    cmd = ["ffmpeg", "-y", "-v", "error", *entrees, "-i", mix, "-filter_complex_script", graphe,
           "-map", "[v]", "-map", f"{n}:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(fd.FPS), "-c:a", "aac", "-b:a", "192k", "-ar", str(fd.SR),
           "-t", f"{total:.3f}", "-movflags", "+faststart", out]
    print(f"Rendu de {len(edl['plans'])} plans ({total:.1f} s)…")
    fd.run(cmd)
    print(f"→ {os.path.relpath(out, ep)}")


if __name__ == "__main__":
    main(fd.ep_dir(sys.argv[1]))
