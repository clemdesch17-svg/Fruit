---
name: fruit-drama-look-cinema
description: Rendu « film » des fruit dramas — mots-clés de look cinéma dans chaque prompt, palette de couleurs fixe par décor, très gros plans d'émotion intense, plans de coupe, « Précédemment » express et transitions au montage.
---

# Look cinéma

But : que chaque partie ressemble à un extrait de film d'animation, comme les plus gros comptes.

## 1. Bloc look (à ajouter dans CHAQUE prompt, après le style)
`cinematic color grading, volumetric light, anamorphic lens look, subtle film grain, shallow depth of field, high detail textures`

## 2. Palette fixe par décor (dans la bible)
Chaque décor a sa lumière et ses couleurs, toujours les mêmes, pour que le spectateur sache où il est en 1 s. Ex. :
- rayon de nuit : bleu nuit + néons roses/verts
- rayon de jour : chaud, doré, saturé
- labo secret : vert froid + ombres dures
- fin heureuse : lever de soleil orange et rose

## 3. Émotion à fond aux moments forts
À chaque moment fort, un **très gros plan sur le visage** :
`extreme close-up of <perso>'s face, intense emotion, <tears streaming / eyes wide in shock / jaw clenched in anger / screaming>`.
Une partie contient au moins 2 très gros plans d'émotion.

## 4. Plans de coupe (B-roll)
4 à 6 par partie (6 à 10 en action) : prompts courts, muets (`No dialogue.`), un objet ou un détail en très gros plan, avec mouvement lent et son. Dans `prod-partie-N.md` : `repliques: []` et `garder: 2` (le montage n'en garde que 2 s).

## 5. Montage (pipeline `fruitpipe.py montage`)
- **« Précédemment » express** : option `--precedemment` → 3 flashs de 0,7 s tirés de la partie précédente, avec un flash blanc, avant le hook (à partir de la Partie 2).
- **Transitions** : dans `prod-partie-N.md`, `transition: flash` sur le premier plan d'une nouvelle scène → flash blanc à l'entrée du plan. Les plans d'une même scène s'enchaînent en coupe sèche.
- Étalonnage commun, netteté, sous-titres 1-2 mots blancs, son normalisé : automatiques.

## 6. Ralenti
Pour un impact ou un moment suspendu : `slow motion` dans le prompt (le générateur le fait mieux qu'un ralenti au montage).
