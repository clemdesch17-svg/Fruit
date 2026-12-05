---
name: fd-learn
description: Boucle d'amélioration après publication d'un épisode fruit drama — consigner les stats TikTok Studio (24 h et 72 h) dans stats/episodes.csv, diagnostiquer (hook, milieu, cliffhanger, format à refaire) et transformer chaque conclusion en règle dans tasks/lessons.md et dans le skill concerné. À utiliser dès que l'utilisateur donne des chiffres de vues.
---

# fd-learn — stats → leçons

## Collecte (24 h puis 72 h)
Demander : vues, temps de visionnage moyen, % regardé en entier, likes, commentaires, partages, enregistrements, nouveaux abonnés.
Ajouter une ligne à `stats/episodes.csv` :
`date,serie,episode,heures_apres,duree_s,vues,temps_moyen_s,pct_entier,likes,commentaires,partages,enregistrements,abonnes`

## Diagnostic
| Signal | Cause | Action |
|---|---|---|
| temps moyen < 5 s | **hook** | `fd-hook` : refaire l'ouverture (mouvement frame 1, texte, impact) |
| bon temps moyen, faible % en entier | **milieu** trop long / trop de persos | `fd-story` : couper, 1 héros + 1 antagoniste |
| bonne complétion, peu d'abonnés | **cliffhanger** ou identité de série faibles | `fd-story` / `fd-publish` : cliffhanger plus fort, nom de série, playlist |
| beaucoup d'enregistrements/partages | format gagnant | **refaire ce format** |
Comparer toujours à l'épisode précédent (tendance), pas seulement en absolu.

## Sortie
- Une règle par conclusion dans `tasks/lessons.md` : `[date] | ce qui a mal tourné | règle pour l'éviter`.
- Mise à jour du skill concerné (fd-hook, fd-story, fd-shots, fd-edit…).

## Exemples
- ✅ « Temps moyen 3,1 s sur la P1 » → règle : *[date] | ouverture statique, 1er mot à 2 s | frame 1 = impact + texte d'accroche* ; mise à jour de fd-hook.
- ❌ Conclure « l'algorithme ne nous aime pas » sans regarder temps moyen ni complétion.
