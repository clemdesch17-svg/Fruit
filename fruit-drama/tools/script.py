"""Lecture de script.md (format commun à shotlist et à l'alignement des sous-titres).

Format :
    # Titre de l'épisode
    ## Scène 1 — vestiaire            ← nouvelle scène (le texte après « — » = lieu/ambiance)
    PATO: Tu joues comme une patate !   ← réplique
    !PATO: Ferme-la, bouffon !          ← réplique IMPORTANTE (3 clips : parle / réaction / large)
    [ACTION] Pato frappe le ballon      ← action (1 clip court)
    [REACTION] Céleri choqué            ← réaction muette
    [INSERT] les crampons dans la boue  ← insert (mains, objet, pieds)
Les mots en MAJUSCULES dans une réplique = mots-clés (jaunes dans les sous-titres).
"""
import difflib
import re
import unicodedata


def norm(m):
    m = unicodedata.normalize("NFD", m.lower())
    m = "".join(c for c in m if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", m)


def lire(path):
    items, scene = [], {"n": 0, "lieu": ""}
    for ligne in open(path, encoding="utf-8"):
        l = re.sub(r"\s*\[\d+[a-z]?\]\s*$", "", ligne.strip())  # « [12] » = n° de plan du doc
        if not l or l.startswith("# ") or l.startswith(">"):
            continue
        if l.startswith("## "):
            lieu = l[3:].split("—", 1)[-1].strip() if "—" in l else l[3:].strip()
            scene = {"n": scene["n"] + 1, "lieu": lieu}
            continue
        m = re.match(r"\[(ACTION|REACTION|RÉACTION|INSERT|LARGE)\]\s*(.+)", l, re.I)
        if m:
            items.append({"type": m.group(1).upper().replace("É", "E").lower(), "texte": m.group(2),
                          "scene": scene})
            continue
        m = re.match(r"(!?)\s*([^:]{1,25}):\s*(.+)", l)
        if m:
            items.append({"type": "replique", "important": bool(m.group(1)), "perso": m.group(2).strip(),
                          "texte": m.group(3).strip(), "scene": scene})
    return items


def mots_script(items):
    out = []
    for it in items:
        if it["type"] == "replique":
            out += [w for w in re.split(r"\s+", it["texte"]) if norm(w)]
    return out


def aligner(mots, script_mots):
    """Remplace le TEXTE des mots whisper par celui du script, en gardant leurs temps réels.

    On cherche la portion du script qui ressemble le plus à la transcription du clip, puis on
    remplace mot à mot (ou en répartissant le temps quand le nombre de mots diffère)."""
    if not mots or not script_mots:
        return mots, 0.0
    a = [norm(m["mot"]) for m in mots]
    b = [norm(w) for w in script_mots]
    sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
    blocs = [x for x in sm.get_matching_blocks() if x.size]
    if not blocs:
        return mots, 0.0
    # fenêtre du script autour des blocs communs les plus denses
    meilleur, score = None, 0
    for x in blocs:
        debut = max(0, x.a - x.b - 3)
        fin = min(len(b), debut + len(a) + 6)
        s = difflib.SequenceMatcher(None, b[debut:fin], a, autojunk=False).ratio()
        if s > score:
            meilleur, score = (debut, fin), s
    if score < 0.5:
        return mots, score
    d0, d1 = meilleur
    sm = difflib.SequenceMatcher(None, b[d0:d1], a, autojunk=False)
    ops = sm.get_opcodes()
    # rogner le script avant/après la transcription
    # aux bords, un « replace » = Grok a improvisé hors script : on garde ce que whisper a entendu
    while ops and ops[0][0] != "equal":
        ops[0] = ("insert",) + ops[0][1:] if ops[0][0] == "replace" else ops[0]
        if ops[0][0] == "insert":
            break
        ops.pop(0)
    while ops and ops[-1][0] != "equal":
        if ops[-1][0] == "replace":
            ops[-1] = ("insert",) + ops[-1][1:]
            break
        ops.pop()
    out = []
    for tag, i1, i2, j1, j2 in ops:
        if tag == "replace" and not (0.5 <= (i2 - i1) / (j2 - j1) <= 2):
            tag = "insert"  # trop différent : on garde whisper
        if tag == "equal":
            for k in range(i2 - i1):
                out.append({**mots[j1 + k], "mot": script_mots[d0 + i1 + k]})
        elif tag == "replace":
            t0, t1 = mots[j1]["debut"], mots[j2 - 1]["fin"]
            n = i2 - i1
            for k in range(n):
                out.append({"mot": script_mots[d0 + i1 + k], "debut": round(t0 + (t1 - t0) * k / n, 3),
                            "fin": round(t0 + (t1 - t0) * (k + 1) / n, 3), "p": 1.0, "aligne": True})
        elif tag == "delete":
            # mots du script non entendus : ignorés (en début/fin de fenêtre c'est normal)
            continue
        elif tag == "insert":
            out += mots[j1:j2]  # whisper entend un mot absent du script : on le garde
    return out, score
