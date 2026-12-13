---
name: shotlist-grok
description: Transformer le script d'un épisode TikTok fruit drama en liste de clips à générer dans Grok Imagine — 1 clip = 1 réplique OU 1 action, 3-6 s, ≤ 10 mots, 3 clips par réplique importante (parle / réaction / large ou insert), prompts anti-temps-mort, cible 35-50 clips pour ~90 s. Script tools/shotlist.py. À utiliser avant la génération, ou quand la QA demande des clips en plus.
---

# shotlist-grok — plus de clips, plus courts, plus variés

Le vrai problème en amont : ~20 longs clips où il ne se passe pas assez. Il faut **35-50 clips de 3-6 s** (on en garde 1,5-3 s chacun).

## Règles
- **1 clip = 1 réplique OU 1 action.** Durée demandée à Grok : 3-6 s (≈ mots / 2,5 + 1,2 s).
- **Réplique ≤ 10 mots** (≈ 2,5 mots/s) ; au-delà, shotlist.py la coupe sur la ponctuation.
- **Réplique importante** (`!PERSO:` dans script.md) → 3 clips : le perso qui parle (serré), la réaction de l'autre (serré, muet), un plan large ou un insert (mains, objet, pieds).
- **Chaque prompt** contient : *« Action starts immediately at frame 1, character already mid-motion, dialogue starts within the first 0.3 seconds, static camera or fast camera move only, no slow zoom, no idle pause at the end. »*
- Un seul perso parle par clip, la réplique dite une fois (règles de `tasks/lessons.md` : mots que Grok prononce mal, pas de « whisper/fast/low », rien sur la bouche, image de départ validée sans texte ni logo).
- Penser aux plans muets dont le montage a besoin : `[REACTION]`, `[INSERT]`, `[LARGE]`, `[ACTION]` — ce sont eux qui permettent de couper une réplique longue sans punch-in.

## script.md
```
# Titre
## Scène 1 — vestiaire
!PATO: Tu joues comme une patate, bouffon !
CELERI: Ferme ta gueule, minable.
[REACTION] Pato serre les poings
[INSERT] les crampons qui grattent le sol
[ACTION] Pato bouscule Céleri contre le casier
```
serie.json : `"persos_visuel": {"PATO": "…EN…"}`, `"voix": {"PATO": "…"}` → copiés dans les prompts.

## Commande
```bash
python3 tools/shotlist.py episodes/<serie>_<ep>    # → out/shotlist.md (tableau + prompts)
```
Après chaque montage, `out/rapport.md` (qa-montage) liste ce qu'il faut regénérer ou ajouter : on l'ajoute au script et on relance shotlist.
