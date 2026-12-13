---
description: Écrit le découpage (decoupage.json) et les prompts Grok (prompts.md) d'une partie, dans la DA de la série — usage : /ecris <histoire> P<n>
argument-hint: <histoire> P<n>
---

Écris la partie `$ARGUMENTS` avec le skill **fruit-drama-production-pack** (section « Dans ce projet »
et Règle d'or 3 d'abord, puis les étapes d'origine).

1. Lire `series/<histoire>/bible.json`, `casting.png` (positions), `da.json` (prompts seulement)
   et le script de la partie (`P<n>/script.md`, doc utilisateur ou `references/`). Script absent →
   l'écrire avec le skill fruit-drama-showrunner (étapes 3 et 4) et le faire valider.
2. Découpage : 35-45 plans, 85-95 s, rythme / caméra de la DA, un `decor` par plan (éclair = changement de lieu), règle bouche,
   plans maîtres par scène, 1 plan = 1 clip → `series/<histoire>/P<n>/decoupage.json`.
3. `python3 montage/verifie_decoupage.py $ARGUMENTS` : zéro erreur, sinon corriger.
4. Prompts (sous-agents IMAGE et VIDÉO en parallèle) → `P<n>/prompts.md` : la liste numérotée
   #1, #2… dans l'ordre exact où l'utilisateur génèrera les clips (chaque plan, puis le clip voix de
   sa réplique hors champ juste après), « Part de : planche casting / image maître SCn », images
   maîtres listées en tête. Lumière, couleur, cadrage et mouvement sont dans les prompts : le
   montage ne modifie pas l'image.
5. Contrôle à froid (sous-agent), corrections, puis montrer `decoupage.json` (tableau court) et les
   5 premiers blocs de prompts. Commit + push.
