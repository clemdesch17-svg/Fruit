---
description: Monte une partie depuis son decoupage.json (montage simple) puis la contrôle — usage : /monte <histoire> P<n>
argument-hint: <histoire> P<n>
---

Monte la partie `$ARGUMENTS` avec le skill **montage-episode** :

1. `cd fruit-drama && python3 montage/monte_episode.py $ARGUMENTS` (en arrière-plan).
2. Regarder quelques images de la vidéo, lire `export/P<n>_rapport.md`.
3. Envoyer `P<n>_final.mp4` et résumer : durée, plans manquants, voix à régénérer, alertes.
