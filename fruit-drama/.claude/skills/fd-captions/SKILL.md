---
name: fd-captions
description: Sous-titres incrustés style TikTok viral pour les épisodes fruit drama — 1 à 3 mots, MAJUSCULES, police Anton, blanc contour noir, mot-clé en jaune, petite animation pop, zone sûre TikTok, texte d'accroche du hook. À utiliser pour régler ou vérifier les sous-titres d'un montage.
---

# fd-captions — sous-titres incrustés

## Style (implémenté dans `pipeline/montage.py`, fonctions `ecrire_ass` / `_morceaux`)
- **1 à 3 mots** par sous-titre, synchronisés au mot près (transcription faster-whisper mot à mot, texte exact du script).
- **MAJUSCULES**, police **Anton** (`assets/fonts/Anton-Regular.ttf`, chargée via `fontsdir`), blanc, contour noir 5 px, légère ombre.
- Position : centre horizontal, **~60 % de la hauteur**.
- **Zone sûre TikTok** : rien d'important dans les 15 % du bas (légende), les 10 % du haut, ni dans la colonne de droite (boutons) → marges latérales larges.
- **Mot-clé émotionnel en jaune** : les mots écrits en MAJUSCULES dans le script (« CENT », « PRESSÉ », « VIOLETS ») ; 1 par réplique max.
- **Pop** : apparition 90 % → 100 % en 80 ms.
- Un sous-titre disparaît 0,6 s après le dernier mot prononcé (pas de texte pendant un silence).

## Texte d'accroche (hook)
Même police, plus gros, haut-centre (sous les 10 % du haut), affiché 0-2,8 s : champ `accroche` (`"LIGNE 1|LIGNE 2"`).

## Fin
Petit « PARTIE N ? » jaune sur les 1,8 dernières secondes, dans la zone sûre, par-dessus l'image (jamais d'écran noir).

## Vérification (obligatoire après tout changement)
Planche du bas d'écran (`crop` 1080×900 depuis y=900, fps=2) : lisible, pas de chevauchement, pas de mot coupé, rien dans la zone des boutons.
