---
description: Monte une partie depuis son decoupage.json puis la contrôle — usage : /monte <histoire> P<n>
argument-hint: <histoire> P<n>
---

Monte la partie `$ARGUMENTS` avec le skill **montage-episode**, puis analyse le résultat avec le
skill **controle-episode**.

1. `cd fruit-drama && python3 montage/monte_episode.py $ARGUMENTS` (en arrière-plan).
2. Si le découpage est refusé : transmettre `export/P<n>_grammaire.md` (corrections pour le créatif), s'arrêter.
3. Sinon : regarder la planche, lire le rapport, envoyer `P<n>_final.mp4` + planche + rapport,
   et résumer ce qu'il faut refaire, par responsable, avec l'id de chaque plan.
