---
description: Range l'inbox (clips, voix, découpage, zips, sons) dans une partie et montre la planche de vérification — usage : /range <histoire> P<n>
argument-hint: <histoire> P<n>
---

Range la partie `$ARGUMENTS` avec le skill **range-episode** :

1. Copier dans `fruit-drama/inbox/` les fichiers joints au message (dans l'ordre, `cp -p`).
2. `cd fruit-drama && python3 montage/range_episode.py $ARGUMENTS`.
3. Si des banques de sons sont vides : `python3 montage/sons_cc0.py`.
4. Si aucune voix n'est déposée et que le CSV existe : `python3 montage/voix_elevenlabs.py $ARGUMENTS --estimer`,
   donner le nombre de caractères et attendre l'accord avant `--generer`.
5. Montrer `export/P<n>_verif_clips.jpg` et résumer : clips associés, versions gardées, voix
   identifiées, ce qui manque. Attendre la validation (« décale… », « échange… »).
6. Si tout est complet et validé → `/monte $ARGUMENTS` ; sinon seulement si l'utilisateur dit « monte quand même ».
