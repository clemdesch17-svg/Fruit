"""Chaîne complète : probe → analyse → edl → sound → subs → render → qa.

    python3 tools/run.py episodes/<serie>_<ep> [--depuis edl] [--hook <clip>]

--depuis <étape> : reprendre à partir d'une étape (ex. après avoir corrigé work/edl.json à la
main : --depuis sound, pour ne PAS recalculer l'EDL). Code retour 1 si la QA échoue.
"""
import sys

import fd

ETAPES = ["probe", "analyse", "edl", "sound", "subs", "render", "qa"]


def main(a):
    ep = fd.ep_dir(a[0])
    depuis = a[a.index("--depuis") + 1] if "--depuis" in a else "probe"
    hook = a[a.index("--hook") + 1] if "--hook" in a else None
    ok = True
    for e in ETAPES[ETAPES.index(depuis):]:
        print(f"\n=== {e} ===")
        m = __import__(e)
        if e == "edl":
            m.main(ep, hook)
        elif e == "qa":
            ok = m.main(ep)
        else:
            m.main(ep)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
