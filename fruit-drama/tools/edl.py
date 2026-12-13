"""Étape 3 — liste de montage (EDL) selon les règles §2.

    python3 tools/edl.py episodes/<serie>_<ep> [--hook <clip_id>]

Lit work/analyse.json, écrit :
  - work/edl.json  : la source de vérité pour sound/subs/render (modifiable à la main)
  - out/edl.md     : la même chose, lisible

Format de work/edl.json (si tu le corriges à la main) :
  plans[] : {n, clip, v_in, duree, punch, role, bloc}      ← image, dans l'ordre ; le temps de
            chaque plan = somme des durées précédentes (supprimer/raccourcir un plan décale la suite)
  audio[] : {bloc, ancre, decalage, clip, s_in, s_out, mots[]}  ← son, accroché au début du plan
            n° « ancre » (+ decalage en s, négatif = J-cut) ; mots[] = sous-titres (corrigeables)
  sfx[]   : {ancre, decalage, type}                         ← type = nom de fichier dans assets/sfx

Principe : un « bloc » = une réplique (ou une action) d'un clip, avec son son continu.
Entre deux blocs on enlève le blanc (≤ 0,15 s entre deux voix) et la coupe image est décalée
du son (J-cut puis L-cut, en alternance). Un bloc trop long est découpé en plusieurs plans :
le perso qui parle → la réaction d'un autre clip pendant que la voix continue → punch-in…
"""
import math
import os
import sys

import fd

R = None  # règles


# ---------------------------------------------------------------- blocs (son)
def phrases(mots, trou):
    out, cur = [], []
    for m in mots:
        if cur and m["debut"] - cur[-1]["fin"] > trou:
            out.append(cur)
            cur = []
        cur.append(m)
    if cur:
        out.append(cur)
    return out


def blocs_du_clip(c, garder_pause=()):
    if c["type"] == "dialogue":
        res = []
        phs = []  # (n° de phrase d'origine, mots) ; garder_pause = n° d'origine à recoller
        for i, ph in enumerate(phrases(c["mots"], R["trou_coupe"])):
            if phs and i in garder_pause:
                phs[-1] = (phs[-1][0], phs[-1][1] + ph)
            else:
                phs.append((i, ph))
        for i, ph in phs:
            res.append({"clip": c["id"], "type": "dialogue", "mots": ph, "phrase": i,
                        "voix": [ph[0]["debut"], ph[-1]["fin"]]})
        return res
    a, b = c["vivant"] if c["vivant"][1] > c["vivant"][0] else (0, c["duree"])
    if c["type"] == "action":
        d = min(R["action_max"], max(R["action_min"], (b - a) * 0.5))
        s0 = max(a, c["pic"] - 0.6 * d)
    else:
        d = min(R["reaction_max"], max(R["reaction_min"], (b - a) * 0.5))
        s0 = max(a, min(b - d, c["pic"] - d / 2))
        s0 = max(0.0, s0)
    return [{"clip": c["id"], "type": c["type"], "mots": [], "voix": None, "phrase": 0,
             "src": [round(s0, 3), round(min(c["duree"], s0 + d), 3)], "pic": c["pic"]}]


# ---------------------------------------------------------------- réactions disponibles
def reserve_reactions(clips):
    """Passages vivants SANS parole de chaque clip (le perso écoute) → plans de réaction."""
    res = []
    for i, c in enumerate(clips):
        a, b = c["vivant"]
        if c["parole"]:
            zones = [(a, c["parole"][0] - 0.15), (c["parole"][1] + 0.3, b)]
        else:
            zones = [(a, b)]
        for z0, z1 in zones:
            z0, z1 = max(0.0, z0), min(c["duree"] - 0.05, z1)
            if z1 - z0 >= R["reaction_min"]:
                zl = [z for z in c["zooms_lents"] if z[0] < z1 and z[1] > z0]
                res.append({"i": i, "clip": c["id"], "z": [z0, z1], "zoom": bool(zl)})
    return res


def prendre_reaction(reserve, i_clip, d, interdits):
    """La réaction la plus proche dans l'histoire (avant d'abord), d'un autre clip."""
    best = None
    for r in reserve:
        if r["clip"] in interdits or r["z"][1] - r["z"][0] < d:
            continue
        dist = abs(r["i"] - i_clip) + (0.5 if r["i"] > i_clip else 0) + (3 if r["zoom"] else 0)
        if best is None or dist < best[0]:
            best = (dist, r)
    if not best or best[0] > 6:
        return None
    r = best[1]
    s = r["z"][0]
    r["z"] = [s + d + 0.1, r["z"][1]]  # ne pas réutiliser le même passage
    return {"clip": r["clip"], "v_in": round(s, 3)}


# ---------------------------------------------------------------- construction
def construire(clips, hook=None, pauses=None):
    """pauses = {clip_id: {n° de phrase}} : phrases recollées (pause naturelle gardée)."""
    pauses = pauses or {}
    blocs = []
    for c in clips:
        blocs += blocs_du_clip(c, pauses.get(c["id"], ()))
    if hook:
        hb = next((b for b in blocs if b["clip"].startswith(hook) and b["type"] == "dialogue"), None)
        if not hb:
            sys.exit(f"--hook {hook} : aucun clip dialogue de ce nom")
        blocs.insert(0, {**hb, "hook": True})

    ma, mp, jl = R["marge_avant"], R["marge_apres"], R["jl"]
    dur = {c["id"]: c["duree"] for c in clips}
    # 1) fenêtre son de chaque bloc + placement sur la timeline (sans blanc entre deux voix)
    t = 0.0
    for k, b in enumerate(blocs):
        if b["voix"]:
            fin_marge = 0.3 if k == len(blocs) - 1 else mp
            b["src"] = [max(0.0, b["voix"][0] - ma), min(dur[b["clip"]], b["voix"][1] + fin_marge)]
        prev = blocs[k - 1] if k else None
        chev = 0.0
        if prev and prev["voix"] and b["voix"]:
            # les deux voix : blanc final = (marge après + marge avant) - chevauchement ≈ 0,10 s
            chev = max(0.0, (b["voix"][0] - b["src"][0]) + (prev["src"][1] - prev["voix"][1]) - 0.10)
        b["t"] = round(t - chev, 4)
        t = b["t"] + (b["src"][1] - b["src"][0])
    total = t

    # 2) points de coupe image entre blocs : J (le son suivant arrive avant l'image) / L / franche
    coupes = [0.0]
    alterne = "J"
    for k in range(1, len(blocs)):
        p, b = blocs[k - 1], blocs[k]
        fin_p = p["t"] + p["src"][1] - p["src"][0]
        franche = (fin_p + b["t"]) / 2 if b["t"] < fin_p else b["t"]
        v, b["coupe"] = franche, "franche"
        if p["voix"] and b["voix"]:
            voix_b = b["t"] + b["voix"][0] - b["src"][0]
            voix_p_fin = p["t"] + p["voix"][1] - p["src"][0]
            if alterne == "J" and voix_b + jl <= fin_p + 0.25:
                v, b["coupe"] = voix_b + jl, "J"
            elif alterne == "L" and voix_p_fin - jl >= b["t"] - min(0.25, b["src"][0]):
                v, b["coupe"] = voix_p_fin - jl, "L"
            alterne = "L" if alterne == "J" else "J"
        if v < coupes[-1] + R["plan_min"]:           # bloc trop court pour décaler la coupe
            v, b["coupe"] = max(franche, coupes[-1] + R["plan_min"]), "franche"
        coupes.append(fd.q(v))
    coupes.append(fd.q(max(total, coupes[-1] + R["plan_min"])))
    blocs[0]["coupe"] = "début"

    # 3) plans image : découpe des blocs trop longs (parle → réaction → punch-in…)
    reserve = reserve_reactions(clips)
    idx = {c["id"]: i for i, c in enumerate(clips)}
    plans, dernier_punch, cadre_prec, a_fusionner = [], -99.0, None, set()

    def autre_cadre(plan, d, a, interdit):
        """Réaction d'un autre clip (voix off) sinon punch-in ; False si rien de dispo."""
        nonlocal dernier_punch
        r = None
        if R["reaction_min"] <= d <= R["reaction_max"] + 0.3:
            r = prendre_reaction(reserve, idx[plan["clip"]], d, {plan["clip"], *interdit})
        if r:
            plan.update(clip=r["clip"], v_in=r["v_in"], role="réaction (voix off)")
            return True
        if a - dernier_punch >= R["punch_intervalle"]:
            plan.update(punch=R["punch"], role=plan["role"] + " · punch-in")
            dernier_punch = a
            return True
        return False

    for k, b in enumerate(blocs):
        V0, V1 = coupes[k], coupes[k + 1]
        decal = b["t"] - b["src"][0]
        # coupes possibles = milieux des blancs entre deux mots (en temps timeline)
        cands = [fd.q(decal + (m1["fin"] + m2["debut"]) / 2) for m1, m2 in zip(b["mots"], b["mots"][1:])]
        cands = [c for c in cands if V0 + R["plan_min"] <= c <= V1 - R["plan_min"]]
        cuts = [V0]
        if b["voix"]:
            n = max(1, math.ceil((V1 - V0) / R["plan_cible_dialogue"]))
            for j in range(1, n):
                cible = V0 + (V1 - V0) * j / n
                ok = [c for c in cands if c > cuts[-1] + 0.6 and c < V1 - 0.6]
                if ok:
                    cuts.append(min(ok, key=lambda c: abs(c - cible)))
        cuts.append(V1)
        j = 0
        while j < len(cuts) - 1:
            a, z = cuts[j], cuts[j + 1]
            d = fd.q(z - a)
            plan = {"clip": b["clip"], "v_in": round(b["src"][0] + (a - b["t"]), 3), "duree": d,
                    "punch": 1.0, "role": "parle" if b["voix"] else b["type"], "bloc": k,
                    "coupe": b["coupe"] if j == 0 else "dans la réplique", "t": a}
            if (plan["clip"], 1.0) == cadre_prec:  # même cadrage que le plan d'avant → autre angle
                # réaction trop longue ? on la raccourcit à un blanc entre deux mots
                if d > R["reaction_max"] + 0.3:
                    court = [c for c in cands if a + 0.8 <= c <= min(a + R["reaction_max"], z - 0.8)]
                    if court:
                        cuts.insert(j + 1, court[-1])
                        z, d = court[-1], fd.q(court[-1] - a)
                        plan["duree"] = d
                interdit = {cadre_prec[0] if cadre_prec else "", blocs[k + 1]["clip"] if k + 1 < len(blocs) else ""}
                if not autre_cadre(plan, d, a, interdit):
                    if j > 0 and plans[-1]["clip"] == b["clip"]:
                        # pas d'autre angle : on ne coupe pas (le plan continue)
                        plans[-1]["duree"] = fd.q(plans[-1]["duree"] + d)
                        if plans[-1]["duree"] > R["plan_max"]:
                            plans[-1]["alerte"] = (f"plan de {plans[-1]['duree']:.1f} s > {R['plan_max']} s : "
                                                   "aucune réaction dispo → générer un plan de réaction")
                        cuts.pop(j)
                        continue
                    if j == 0 and plans and plans[-1]["clip"] == b["clip"]:
                        a_fusionner.add(k)  # même clip, phrase suivante : on garde la pause naturelle
                    plan["alerte"] = "même cadrage que le plan d'avant (ni réaction ni punch-in dispo)"
            if plan["role"].startswith("réaction"):
                plan["v_in"] = round(max(0.0, min(plan["v_in"], dur[plan["clip"]] - d)), 3)
            elif plan["v_in"] < -0.01 or plan["v_in"] + d > dur[plan["clip"]] + 0.05:
                plan["alerte"] = "le plan sort du clip source"
            if d > R["plan_max"]:
                plan["alerte"] = f"plan de {d:.1f} s > {R['plan_max']} s"
            cadre_prec = (plan["clip"], plan["punch"])
            plans.append(plan)
            j += 1
    for n, p in enumerate(plans, 1):
        p["n"] = n

    # 4) audio accroché aux plans + SFX
    audio, sfx = [], []
    for k, b in enumerate(blocs):
        ancre = next(p for p in plans if p["t"] + p["duree"] > b["t"] - 1e-6)
        audio.append({"bloc": k, "ancre": ancre["n"], "decalage": round(b["t"] - ancre["t"], 4),
                      "clip": b["clip"], "s_in": round(b["src"][0], 3), "s_out": round(b["src"][1], 3),
                      "type": b["type"], "coupe": b["coupe"], "phrase": b["phrase"],
                      "mots": [{"mot": m["mot"], "debut": m["debut"], "fin": m["fin"]} for m in b["mots"]]})
        if b["type"] == "action":
            p0 = next(p for p in plans if p["bloc"] == k)
            sfx.append({"ancre": p0["n"], "decalage": 0.0, "type": "whoosh"})
            sfx.append({"ancre": p0["n"], "decalage": round(max(0.0, b["pic"] - b["src"][0]), 3), "type": "impact"})
    for p in plans:
        p.pop("t", None)
    return {"plans": plans, "audio": audio, "sfx": sfx}, a_fusionner


# ---------------------------------------------------------------- utilitaires partagés
def timeline(edl):
    """Temps de début de chaque plan (cumul des durées) + temps absolu de chaque segment son."""
    t, tp = 0.0, {}
    for p in edl["plans"]:
        tp[p["n"]] = t
        t += p["duree"]
    for a in edl["audio"]:
        a["t"] = tp.get(a["ancre"], 0.0) + a["decalage"]
    for s in edl["sfx"]:
        s["t"] = tp.get(s["ancre"], 0.0) + s["decalage"]
    return tp, t


def markdown(edl, clips):
    tp, total = timeline(edl)
    L = [f"# EDL — {len(edl['plans'])} plans, {total:.1f} s", "",
         "Corrige `work/edl.json` (pas ce fichier) puis relance `sound`, `subs`, `render`, `qa`.", "",
         "| # | t | durée | clip | entrée | cadre | rôle | coupe | réplique (sous-titres) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for p in edl["plans"]:
        t0 = tp[p["n"]]
        mots = []
        for a in edl["audio"]:
            for m in a["mots"]:
                tm = a["t"] + m["debut"] - a["s_in"]
                if t0 <= tm < t0 + p["duree"]:
                    mots.append(m["mot"])
        cadre = "punch 115 %" if p["punch"] > 1 else "normal"
        al = f" ⚠ {p['alerte']}" if p.get("alerte") else ""
        L.append(f"| {p['n']} | {t0:5.2f} | {p['duree']:.2f} | {p['clip']} | {p['v_in']:.2f} | {cadre} | "
                 f"{p['role']} | {p['coupe']} | {' '.join(mots)}{al} |")
    L += ["", "## Son", "", "| bloc | t | clip | source | coupe | type |", "|---|---|---|---|---|---|"]
    for a in edl["audio"]:
        L.append(f"| {a['bloc']} | {a['t']:.2f} | {a['clip']} | {a['s_in']:.2f}→{a['s_out']:.2f} | {a['coupe']} | {a['type']} |")
    if edl["sfx"]:
        L += ["", "## Bruitages", ""] + [f"- {s['t']:.2f} s : {s['type']}" for s in edl["sfx"]]
    inutil = [c["id"] for c in clips if not any(p["clip"] == c["id"] for p in edl["plans"])]
    if inutil:
        L += ["", "## Clips non utilisés", "", ", ".join(inutil)]
    return "\n".join(L) + "\n"


def main(ep, hook=None):
    global R
    conf = fd.serie(ep)
    R = conf["regles"]
    clips = fd.lire(ep, "analyse.json")["clips"]
    hook = hook or conf.get("hook")
    pauses = {}
    for _ in range(30):  # recolle les phrases d'un même clip quand on ne peut pas changer d'angle
        edl, fus = construire(clips, hook, pauses)
        if not fus:
            break
        bl = edl["audio"]
        for k in fus:
            pauses.setdefault(bl[k]["clip"], set()).add(bl[k]["phrase"])
    fd.ecrire(ep, "edl.json", edl)
    md = markdown(edl, clips)
    open(os.path.join(ep, "out", "edl.md"), "w").write(md)
    _, total = timeline(edl)
    d = [p["duree"] for p in edl["plans"]]
    print(f"→ {len(d)} plans, {total:.1f} s, moyenne {total/len(d):.2f} s, max {max(d):.2f} s, "
          f"{sum(1 for p in edl['plans'] if p['punch'] > 1)} punch-in, "
          f"{sum(1 for p in edl['plans'] if 'réaction' in p['role'])} réactions en voix off, "
          f"{sum(1 for p in edl['plans'] if p.get('alerte'))} alertes")
    print("   work/edl.json + out/edl.md écrits")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(fd.ep_dir(a[0]), a[a.index("--hook") + 1] if "--hook" in a else None)
