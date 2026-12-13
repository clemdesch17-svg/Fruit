---
description: Réécrit le découpage et les prompts d'une partie avec la grammaire et la DA actuelles, en gardant l'histoire et les répliques — usage : /refais <histoire> P<n>
argument-hint: <histoire> P<n>
---

Refais la partie `$ARGUMENTS` avec le skill **fruit-drama-production-pack**, comme `/ecris`, sauf :

1. **On garde l'histoire et les répliques.** Source des répliques, dans cet ordre : partie publiée
   (`series/<histoire>/episodes/S01E0<n>/shots.json` → `plans[].repliques`, prompts dans
   `episodes/S01E0<n>/prompts/`), sinon `P<n>/decoupage.json` existant, sinon le doc de l'utilisateur.
   Une réplique peut être coupée en deux (règle bouche, ~5 s max par prise Grok) et recevoir son mot
   clé en MAJUSCULES, mais pas réécrite. Signaler toute réplique qu'il faudrait changer, sans la changer.
2. Les fichiers existants de `P<n>/` deviennent `decoupage.json.ancien`, `prompts.md.ancien`.
3. Appliquer la grammaire actuelle : 35-45 plans, 85-95 s, 9 types, règle bouche, plans maîtres,
   1 plan = 1 clip, liste de prompts numérotée dans l'ordre de génération, voix Grok (à l'écran dans
   le prompt vidéo, hors champ en clips voix insérés après leur plan), et la DA de `da.json` (bloc
   image dans chaque prompt, caméra, rythme, musique). Montage simple : rien à prévoir pour
   les transitions, juste un `decor` par plan.
4. `python3 montage/verifie_decoupage.py $ARGUMENTS` : zéro erreur.
5. **Montrer `decoupage.json` (tableau court) et les 5 premiers prompts, avec ce qui change par
   rapport à la version publiée (nombre de plans, durée, répliques coupées, DA), puis attendre
   la validation avant d'écrire le reste.**
