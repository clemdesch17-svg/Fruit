---
name: qa-montage
description: Contrôle qualité bloquant d'un épisode TikTok fruit drama monté avec tools/ — durée 80-100 s, ≥ 45 plans, moyenne 1,5-2,2 s, aucun plan > 4 s, 0 silence > 0,25 s, −14 LUFS ±1, 0 plans identiques consécutifs, 1er mot < 0,5 s, synchro lèvres, planche contact, clips à regénérer. Script tools/qa.py. Refuser de livrer si une cible est ratée.
---

# qa-montage — rien n'est « terminé » sans ça

```bash
python3 tools/qa.py episodes/<ep>      # → out/rapport.md + out/planche.jpg ; code retour 1 = NON LIVRABLE
```

| Mesure | Cible |
|---|---|
| Durée totale | 80–100 s |
| Nombre de plans | ≥ 45 |
| Durée moyenne d'un plan | 1,5–2,2 s |
| Plan le plus long | ≤ 4 s |
| Silences > 0,25 s (−35 dB) | 0 |
| Loudness intégrée | −14 LUFS ± 1 (true peak ≤ −1) |
| Plans consécutifs quasi identiques | 0 |
| Premier mot prononcé | avant 0,5 s |
| Synchro lèvres (plans où le perso parle) | 0 décalage |

Commandes de vérif utilisées :
```bash
ffmpeg -i out/final.mp4 -vf "select='gt(scene,0.25)',showinfo" -an -f null -   # coupes
ffmpeg -i out/final.mp4 -af silencedetect=n=-35dB:d=0.25 -vn -f null -        # silences
ffmpeg -i out/final.mp4 -af loudnorm=print_format=summary -f null -           # loudness
```
Cibles ajustables par série : serie.json `"cibles_qa": {...}` (seulement sur décision de l'utilisateur).

## Règles
1. Une cible ratée → corriger l'EDL (`work/edl.json` ou réglages) et re-rendre. **Ne pas livrer.**
2. Si la cible est ratée faute de matière (pas assez de clips, pas de réaction pour couper une réplique longue, pas de musique/ambiance) : le dire franchement et donner la liste « À générer en plus » du rapport (→ `shotlist-grok`), ne pas maquiller (pas de plan muet en plus, pas de ralenti).
3. **Regarder** `out/planche.jpg` (1 image / 1,5 s) avant de dire quoi que ce soit : visage coupé, sous-titre sur un visage, réaction qui n'a pas de sens, perso qui change d'apparence, logo/texte parasite.
4. Le rapport liste les clips inutilisables : non utilisés, trop morts, zoom lent, voix peu claire (whisper hésite), texte loin du script, réplique trop courte pour le clip.
5. Montrer à l'utilisateur l'EDL (`out/edl.md`), le rapport et la planche avant de dire « fini ».
6. Toute erreur corrigée → `tasks/lessons.md` (date | ce qui a mal tourné | règle pour l'éviter).
