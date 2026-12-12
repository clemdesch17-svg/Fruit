---
description: Range l'inbox (clips Grok de plan et clips voix, découpage, zips, sons) dans une partie et montre la planche de vérification — usage : /range <histoire> P<n>
argument-hint: <histoire> P<n>
---

Range la partie `$ARGUMENTS` avec le skill **range-episode** :

1. Copier dans `fruit-drama/inbox/` les fichiers joints au message (dans l'ordre, `cp -p`).
2. `cd fruit-drama && python3 montage/range_episode.py $ARGUMENTS`.
3. Si des banques de sons sont vides : `python3 montage/sons_cc0.py`.
4. Montrer `export/P<n>_verif_clips.jpg` et résumer : clips rangés dans l'ordre de génération, clips voix,
   alertes « ordre décalé ? », versions gardées, taux de mots reconnus (🔴 < 85 % = à régénérer
   dans Grok, avec les mots en cause), ce qui manque. Attendre la validation (« décale… », « échange… »).
5. Si tout est complet et validé → `/monte $ARGUMENTS` ; sinon seulement si l'utilisateur dit « monte quand même ».
