---
name: montage-episode
description: Monter une partie de série TikTok fruit drama à partir de series/<histoire>/P<n>/decoupage.json et des clips Grok rangés par /range — « monte <histoire> P<n> », « /monte », « remonte la partie ». Montage simple : clips dans l'ordre coupés à leur durée, son des clips tel quel, musique basse qui baisse quand on parle, sous-titres karaoké (Anton, blanc, mot clé vert), éclair seulement au changement de lieu, carte « PARTIE N ». Puis contrôle court.
---

# montage-episode — « monte <histoire> P<n> »

Doc complète : `fruit-drama/montage/README.md`.

## Déroulé
1. Vérifier `fruit-drama/series/<histoire>/P<n>/` : `decoupage.json`, `clips/`, `voix.json`
   (écrit par /range). S'il manque, lancer `/range` d'abord.
2. Lancer (en arrière-plan, quelques minutes) :
   ```bash
   cd fruit-drama && python3 montage/monte_episode.py <histoire> P<n>
   ```
   Le contrôle court est lancé à la fin.
3. Regarder quelques images de `export/P<n>_final.mp4` (planche ffmpeg, Read) et lire
   `export/P<n>_rapport.md`.
4. Livrer : la vidéo + 3 lignes (durée, plans manquants, voix à régénérer, alertes).
5. Commit + push (jamais `build/`).

## Ce que fait le script (rien d'autre)
- Clips dans l'ordre, coupés à leur durée ; image jamais modifiée (format 1080×1920 seulement).
- Son des clips tel quel ; réplique trop longue → continue sur le plan suivant (baissé dessous) ;
  répliques hors champ par-dessus.
- Musique basse avec ducking ; whoosh sur chaque éclair, boom sur la carte. Aucun autre bruitage.
- Sous-titres karaoké 1-3 mots, Anton, blanc contour noir, mot en MAJUSCULES du texte en vert.
- Éclair seulement quand `decor` change ; coupes sèches sinon.
- Fin : 0,3 s de noir, « PARTIE N » centrée, boom.
- `flashback: true` → noir et blanc (seul effet d'image possible, et seulement si demandé).

## Pièges
- Ne pas ajouter d'effet, de filtre ou de bruitage : décision de l'utilisateur (vidéos simples).
- Ne jamais dire « c'est prêt » sans avoir regardé des images de la vidéo et lu le rapport.
