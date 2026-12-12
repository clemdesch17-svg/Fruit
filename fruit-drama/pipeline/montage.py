"""Assemblage ffmpeg : clips -> vidéo TikTok 1080x1920.

- chaque clip remis à l'échelle en 1080x1920 (recadrage si besoin)
- sous-titres ASS colorés par personnage (couleurs de la bible)
- musique optionnelle : series/<titre>/musique.mp3 (ou .m4a/.wav), mixée sous les voix
- carte « Partie X/4 — la suite demain » sur les 2,5 dernières secondes
"""
import glob
import json
import os
import subprocess

POLICE = "Anton"   # fd-captions : police condensée grasse, MAJUSCULES
DOSSIER_POLICES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
FICHIER_POLICE = os.path.join(DOSSIER_POLICES, "Anton-Regular.ttf")
JAUNE = "&H003DD9FF"   # #FFD93D en ASS (BGR)


def duree(chemin):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", chemin],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def a_audio(chemin):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                          "-of", "csv=p=0", chemin], capture_output=True, text=True).stdout
    return bool(out.strip())


def _ass_couleur(hexa):
    h = hexa.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def _t(s):
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _echappe(texte):
    return texte.replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", "\\N")


def _echappe_dt(texte):
    """Texte sûr pour drawtext (apostrophes, deux-points, %)."""
    return (str(texte).replace("\\", "\\\\").replace("'", "\u2019").replace(":", "\\:")
            .replace("%", "\\%"))


def _morceaux(repliques, mots, d):
    """Découpe les répliques en morceaux de 2-3 mots, chacun affiché pendant qu'il est prononcé.

    `repliques` = [{perso, texte}, ...] dans l'ordre où elles sont dites ; `mots` = mots
    repérés dans le clip [[mot, début, fin], ...]. On garde le texte exact du script et on
    prend le timing de la voix. Retourne [(début, fin, perso, texte), ...].
    """
    jetons = []
    for r in repliques:
        for j in r["texte"].split():
            # « ! », « ?! », « » »… collés au mot d'avant (espace française avant la ponctuation)
            if jetons and jetons[-1][0] == r["perso"] and not any(ch.isalnum() for ch in j):
                jetons[-1] = (r["perso"], jetons[-1][1] + "\u00a0" + j)
            else:
                jetons.append((r["perso"], j))
    if not jetons:
        return []
    if mots:
        debut, fin = mots[0][1], mots[-1][2]
    else:                                   # pas de voix repérée : répliques sur tout le plan
        debut, fin = 0.3, d - 0.3
    mots = [m for m in mots if any(ch.isalnum() for ch in m[0])] if mots else mots   # « ! » seul = pas un mot
    if mots:
        debut, fin = mots[0][1], mots[-1][2]
    if len(mots or []) == len(jetons):
        temps = [(m[1], m[2]) for m in mots]
    else:                                   # répartition proportionnelle à la longueur des mots
        poids = [len(j) + 1 for _, j in jetons]
        tot, acc, temps = sum(poids), 0, []
        for p in poids:
            a = debut + (fin - debut) * acc / tot
            acc += p
            temps.append((a, debut + (fin - debut) * acc / tot))
    groupes, cur = [], []
    for i, (perso, j) in enumerate(jetons):
        if cur and jetons[cur[0]][0] != perso:      # un morceau ne mélange jamais deux personnages
            groupes.append(cur)
            cur = []
        cur.append(i)
        if len(cur) == 2 or j[-1] in ".?!,…" or len(j) > 7:
            groupes.append(cur)
            cur = []
    if cur:
        groupes.append(cur)
    out = []
    for k, g in enumerate(groupes):
        a = temps[g[0]][0]
        fin_dit = temps[g[-1]][1] + 0.6          # pas de sous-titre qui traîne pendant un silence
        b = min(temps[groupes[k + 1][0]][0], fin_dit) if k + 1 < len(groupes) else min(d - 0.05, temps[g[-1]][1] + 0.35)
        out.append((max(0.0, a - 0.05), max(b, a + 0.25), jetons[g[0]][0],
                    " ".join(jetons[i][1] for i in g)))
    return out


def _texte_sous_titre(txt):
    """MAJUSCULES ; un mot écrit en capitales dans le script (« CENT », « PRESSÉ ») passe en jaune (1 max)."""
    out, jaune = [], False
    for m in txt.split(" "):
        lettres = [c for c in m if c.isalpha()]
        cle = len(lettres) >= 3 and all(c.isupper() for c in lettres)
        m2 = _echappe(m.upper())
        if cle and not jaune:
            m2 = f"{{\\c{JAUNE}}}{m2}{{\\c&H00FFFFFF}}"
            jaune = True
        out.append(m2)
    return " ".join(out)


def ecrire_ass(chemin, bib, plans, durees, mots_par_plan=None, decalage=0.0):
    mots_par_plan = mots_par_plan or [None] * len(plans)
    styles = []
    for pid, p in bib["personnages"].items():
        # fd-captions : blanc, contour noir 5 px, légère ombre, centre à ~60 % de la hauteur,
        # marges latérales larges (colonne de boutons TikTok à droite)
        styles.append(f"Style: {pid},{POLICE},118,&H00FFFFFF,&H00FFFFFF,&H00000000,"
                      "&H99000000,0,0,0,0,100,100,1,0,1,5,2,2,130,170,700,1")
    styles.append(f"Style: ecran,{POLICE},64,&H00FFFFFF,&H00FFFFFF,&H00000000,&HAA000000,0,0,0,0,"
                  "100,100,0,0,3,14,0,8,80,80,380,1")
    ev, t = [], decalage
    for plan, d, mots in zip(plans, durees, mots_par_plan):
        morceaux = _morceaux(plan.get("repliques", []), mots or [], d)
        # jamais deux sous-titres à l'écran en même temps
        morceaux = [(a, min(b, morceaux[k + 1][0] - 0.02) if k + 1 < len(morceaux) else b, p_, t_)
                    for k, (a, b, p_, t_) in enumerate(morceaux)]
        for a, b, perso, txt in morceaux:
            if b - a < 0.08:
                continue
            # petit effet « pop » à l'apparition
            ev.append(f"Dialogue: 0,{_t(t + a)},{_t(t + b)},{perso},,0,0,0,,"
                      f"{{\\fscx90\\fscy90\\t(0,80,\\fscx100\\fscy100)}}{_texte_sous_titre(txt)}")
        if plan.get("texte_ecran"):
            ev.append(f"Dialogue: 0,{_t(t + 0.1)},{_t(t + d - 0.1)},ecran,,0,0,0,,{_echappe(plan['texte_ecran'])}")
        t += d
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n"
                "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
                "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, "
                "Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                + "\n".join(styles) +
                "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
                + "\n".join(ev) + "\n")


def assembler(dossier_serie, bib, partie, clips, sortie, couper=True, fin=4.0, rappel=None):
    tmp = os.path.join(os.path.dirname(sortie), "_montage")
    os.makedirs(tmp, exist_ok=True)
    # 0 bis) enlever le bourdonnement de fond de Grok (profil = fin muette de chaque clip)
    if partie.get("debruiter"):
        import debruiter
        clips = [debruiter.debruiter(c, os.path.join(tmp, "propre"), prop=0.85) for c in clips]
    # 0) repérer les mots prononcés (sous-titres + coupe des silences)
    import transcrire
    mots = transcrire.mots_des_clips(clips, os.path.join(os.path.dirname(clips[0]), "mots.json"))
    plans = partie["plans"][:len(clips)]
    fenetres, mots_par_plan = [], []
    for k, (p, c) in enumerate(zip(plans, clips)):
        m = mots.get(os.path.basename(c)) if p.get("repliques") else None
        d0 = duree(c)
        if m and p.get("entier"):   # plan COMBAT : on garde tout le clip (cris sous-titrés)
            a, b = 0.0, d0
            m = [[w, s0, s1] for w, s0, s1 in m]
        elif m:   # on coupe les longs silences avant le 1er mot et après le dernier
            # le plan 1 garde son début (image d'accroche) ; ailleurs 0,5 s d'air avant la voix
            # coupe serrée « série » : on entre juste avant la 1re parole et on sort juste après la
            # dernière → pas de pose de fin (tête baissée, personnages figés), ça enchaîne
            a = 0.0 if (k == 0 or not couper) else max(0.0, m[0][1] - 0.3)
            # le dernier plan garde sa fin (réaction / cliffhanger avant la carte « Abonne-toi »)
            b = d0 if (not couper or k == len(plans) - 1) else min(d0, max(m[-1][2] + 0.25, a + 2.5))
            m = [[w, s0 - a, s1 - a] for w, s0, s1 in m]
        else:   # plan muet (plan de coupe / insert) : on garde `garder` secondes (défaut : tout)
            a, b = 0.0, min(d0, float(p.get("garder", d0)))
        # réglage à la main (prod-partie-N.md) : `debut` / `fin` en secondes dans le clip
        if p.get("debut") is not None or p.get("fin") is not None:
            a2 = float(p.get("debut", a)); b2 = min(d0, float(p.get("fin", b)))
            if m:
                m = [[w, s0 + a - a2, s1 + a - a2] for w, s0, s1 in m]
            a, b = a2, b2
            if m:   # ne garder que les mots prononcés dans la fenêtre choisie
                m = [w for w in m if w[1] >= -0.15 and w[2] <= (b - a) + 0.15]
        fenetres.append((a, b))
        mots_par_plan.append(m)
    # 1) normaliser chaque clip (1080x1920, 30 i/s, audio stéréo 48 kHz, silence si absent)
    norm, durees = [], []
    for i, c in enumerate(clips):
        o = os.path.join(tmp, f"n{i:02d}.mp4")
        a, b = fenetres[i]
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", c, "-ss", f"{a:.3f}", "-to", f"{b:.3f}"]
        if not a_audio(c):
            cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest"]
        vf_clip = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
        if plans[i].get("punch"):   # punch-in léger (5-10 %) sur une réplique forte
            f = float(plans[i]["punch"])
            vf_clip += f",scale={round(1080 * f / 2) * 2}:{round(1920 * f / 2) * 2},crop=1080:1920"
        for z in plans[i].get("flou", []):   # effacer un logo : [x, y, l, h] (+ t0, t1 en secondes du rush source) en coords 1080x1920
            x, y, l, h = (int(v) for v in z[:4])
            x, y = max(1, x), max(1, y)
            l, h = min(l, 1078 - x), min(h, 1918 - y)
            quand = f":enable='between(t,{z[4]},{z[5]})'" if len(z) >= 6 else ""
            vf_clip += f",delogo=x={x}:y={y}:w={l}:h={h}{quand}"
        if plans[i].get("transition") == "flash":     # changement de scène : flash blanc à l'entrée
            vf_clip += ",fade=t=in:st=0:d=0.25:color=white"
        cmd += ["-vf", vf_clip,
                "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-ar", "48000", "-ac", "2", o]
        subprocess.run(cmd, check=True)
        norm.append(o)
        durees.append(duree(o))
    # 1 bis) « Précédemment » express : 3 flashs de 0,7 s tirés de la partie précédente
    rappel_dur = 0.0
    if rappel:
        flashs = []
        for j, (c, milieu) in enumerate(rappel):
            o = os.path.join(tmp, f"r{j}.mp4")
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0, milieu - 0.35):.2f}", "-t", "0.7", "-i", c]
            if not a_audio(c):
                cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest"]
            cmd += ["-vf", "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
                    "fps=30,setsar=1,fade=t=in:st=0:d=0.12:color=white,eq=saturation=0.6",
                    "-af", "volume=0.5", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2", o]
            subprocess.run(cmd, check=True)
            flashs.append(o)
        rappel_dur = sum(duree(f) for f in flashs)
        norm = flashs + norm
    total = sum(durees) + rappel_dur
    # 2) concat
    lst = os.path.join(tmp, "liste.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(n)}'\n" for n in norm)
    brut = os.path.join(tmp, "brut.mp4")
    # pas de carte de fin (un écran noir fait swiper) : coupe nette sur le dernier plan
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-ar", "48000", brut], check=True)
    # 3) sous-titres + accroche + « Partie N ? » + musique
    ass = os.path.join(tmp, "sous-titres.ass")
    # sous-titres calés sur le moment où chaque mot est prononcé
    ecrire_ass(ass, bib, plans, durees, mots_par_plan, decalage=rappel_dur)
    n, tot = partie["partie"], partie["total"]
    suite = partie.get("fin_texte") or (f"PARTIE {n + 1} ?" if n < tot else "SAISON 2 ?")
    police = FICHIER_POLICE
    vf = ("eq=contrast=1.07:saturation=1.15:gamma=0.98,unsharp=5:5:0.7:5:5:0.0,"
          f"ass='{ass}':fontsdir='{DOSSIER_POLICES}'")
    # accroche : texte d'enjeu en gros dès la 1re image (champ `accroche` de prod-partie-N.md)
    accroche = partie.get("accroche")
    if accroche:
        lignes = [l.strip() for l in str(accroche).split("|") if l.strip()]
        for i, l in enumerate(lignes):
            vf += (f",drawtext=fontfile={police}:text='{_echappe_dt(l)}':fontcolor=white:fontsize=104:"
                   f"borderw=8:bordercolor=black:shadowx=3:shadowy=3:x=(w-text_w)/2:y=210+{i}*125:"
                   f"enable='lt(t,{rappel_dur + float(partie.get('accroche_duree', 2.8))})'")
    # fin : petit « Partie N ? » sur les 1,8 dernières secondes, par-dessus l'image (pas d'écran noir)
    vf += (f",drawtext=fontfile={police}:text='{suite}':fontcolor=0xFFD93D:fontsize=80:borderw=7:"
           f"bordercolor=black:x=(w-text_w)/2:y=h*0.80:enable='gte(t,{max(0.0, total - 1.8)})'")
    musique = next(iter(sorted(glob.glob(os.path.join(dossier_serie, "musique.*")))), None)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", brut]
    if musique:
        cmd += ["-stream_loop", "-1", "-i", musique, "-filter_complex",
                f"[1:a]volume=0.18,afade=t=out:st={max(0, total - 2)}:d=2[m];"
                "[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                "-map", "0:v", "-map", "[a]"]
    if not musique:
        cmd += ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
    cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", sortie]
    subprocess.run(cmd, check=True)
    return total, bool(musique)
