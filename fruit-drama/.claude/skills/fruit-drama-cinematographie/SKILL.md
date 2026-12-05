---
name: fruit-drama-cinematographie
description: Mise en scène claire pour les clips fruit drama dans Grok Imagine — méthode de la « partition minutée » (caméra + action + réplique + son par tranche de secondes, modèle : le combat de boxe Star/Pitaya), règles anti-bug (tout ce qui compte est dans l'image de départ, solo/duo pour l'action, jamais face caméra), recettes de plans qui ont marché et check-list. À charger pour écrire ou corriger n'importe quel prompt vidéo.
---

# Mise en scène claire — chaque plan se comprend sans le son

## 1. Le modèle : la « partition minutée »
Le plan 9 de la P1 du Pressoir (combat de boxe Star contre Pitaya, `series/le-pressoir/grok-partie-1.md`) est la référence : naturel, lisible, spectaculaire. Ce qui le rend bon, et qu'on applique à **tous** les plans, dialogues compris :
1. **Le temps est découpé en tranches** (6 s : 0-2 / 2-4 / 4-6 ; 10 s : 0-3 / 3-6 / 6-8 / 8-10).
2. **Dans chaque tranche, une seule chose claire** : une action ET la réponse de l'autre (attaque + esquive ; réplique + réaction ; geste + regard).
3. **La caméra est écrite par tranche aussi** (`CAMERA: 0-3 s: … ; 3-6 s: …`) et change à chaque tranche.
4. **Les répliques sont accrochées aux gestes** (`at the very start`, `on her fire hook`, `at the end`).
5. **Le son est placé par tranche** (whoosh 0-3 s, feu 3-6 s, impact 6-8 s…).
6. **Le décor participe** (caisses qui tombent, brume, lumière qui clignote) et les persos réagissent au décor.
7. **Ça commence dès la 1re image** (`starts at the very first frame, they never pose`) et finit en plein mouvement (`ends mid-action, no ending pose`).

Squelette d'un prompt :
```
[bloc style] / CAMERA: tranche par tranche / Setting + palette + foule vivante /
Characters from the image, exactly… (fiches mot pour mot, gauche → droite) / Stickers readable /
ACTION tranche par tranche (une action + une réponse chacune) / sécurité anime /
Répliques accrochées aux gestes + fiche voix + direction humaine (voir fruit-drama-jeu-et-voix) /
émotion + ends mid-action / Sound: tranche par tranche / No subtitles, no music.
```

## 2. Règles anti-bug Grok (toutes vérifiées sur des clips ratés)
1. **Tout perso qui agit est DANS l'image de départ.** Sinon Grok l'invente (patate de dos, sans étiquette).
2. **Tout objet clé est DÉJÀ visible dans l'image de départ** (porte, cageot, téléphone). Une caméra qui « va chercher » un objet absent = coupe floue + morphing (P1 plan 10). Sinon : objet hors champ, ou nouvelle image de référence.
3. **La caméra ne monte pas, ne recule pas vers du vide** : `the camera stays at the same height`, jamais de pull-back en plan large sur une action.
4. **Action = solo ou duo.** Un groupe de 3-4 reste aligné et figé (2 essais ratés). Groupes seulement pour parler ou réagir.
5. **Personne ne regarde la caméra** : `Nobody looks at the camera`, persos de trois quarts ou de profil, visages visibles.
6. **Persos grands dans l'image au départ** (plein pied ou mi-corps), même nombre de persos du début à la fin : `the same two characters the whole time, both visible in every frame, nobody leaves the shot`.
7. **Le K.O. (PRESSÉ, étiquette grise) dans un plan de coupe séparé**, jamais au milieu d'un combat.
8. **Pas d'ENCHAÎNE depuis une image où un visage est caché ou petit** → repartir de l'image de référence.
9. **Jamais deux plans de suite avec le même cadrage** ni le même mouvement.

## 3. Recettes qui ont marché (à recopier)
| Besoin | Recette | Exemple réussi |
|---|---|---|
| Combat | boxe + magie anime : garde, jeu de jambes, slip/duck/weave, chaque coup chargé de pouvoir, 4 tranches attaque/réponse, caméra ras du sol → épaule qui tourne + ralenti → travelling → très gros plan cri | P1 plan 9 Star/Pitaya |
| Héros qui cache sa force | il esquive SANS regarder, mains dans les poches, épaules qui ondulent ; ralenti dès la 1re image ; travelling latéral | P1 plan 11 Figo et les cageots |
| Révélation de pouvoir | objet déjà au-dessus d'eux, rattrapé d'UNE main, fissure violette au sol, poussière qui cache tout, push-in sur les yeux qui s'allument | P1 plan 12 |
| Cliffhanger | perso seul, voix hors champ, main sur l'étiquette qui se décolle, lumière qui fuit, silhouette au fond présente dès la 1re image | P1 plan 14 |
| Dialogue à 2 | partition 0-2/2-4/4-6, chacun fait quelque chose (se dépoussière, croise les bras) et réagit, caméra qui tourne lentement | P1 plan 13 |
| Plan de coupe | 1 seul geste fort, 2-3 s gardées, sans parole | P1 plans 7, 11 |

## 4. Rythme d'une partie (retour d'audience du 05/12/2026)
- **60-70 s max** (rétention d'abord, juste au-dessus d'1 min pour la rémunération) : 9-10 plans, dont 1-2 combats de 10 s. Compter au script, pas au montage.
- **Les 2 premières secondes posent l'enjeu** : on ouvre sur l'action la plus forte (impact, menace) + texte d'accroche à l'écran (`accroche: "LIGNE 1|LIGNE 2"` dans prod-partie-N.md, ~2,8 s).
- **Peu de personnages à la fois** : une partie suit 1-2 persos principaux (P1 du Pressoir = le 5 contre le 99) ; les autres arrivent progressivement, en décor d'abord.
- **Pas de carte de fin** (l'écran noir fait swiper) : coupe nette sur le meilleur plan (révélation, cliffhanger) + petit « Partie N ? » ajouté par le montage.
- Alterner solo / duo / groupe et large / serré / insert. Les 3 derniers plans resserrent vers le cliffhanger.

## 5. Montage (`fruitpipe.py montage <serie> <N>`)
- Dialogues resserrés autour de la voix ; `entier: true` pour garder tout le clip ; `garder: X` pour un plan muet ; `debut` / `fin` pour choisir la fenêtre à la main.
- Un clip abîmé (passage flou) se sauve en coupant le passage et en recollant les deux morceaux comme une coupe de film.
- Toujours vérifier une planche (image + bas d'écran) et la transcription de chaque clip avant de valider.

## 6. Check-list avant d'envoyer un prompt
- [ ] Partition minutée : caméra, action, son écrits par tranche ?
- [ ] Chaque tranche = une action + la réponse de l'autre ?
- [ ] Tous les persos et objets qui comptent sont dans l'image de départ ?
- [ ] Action en solo/duo ; groupe seulement pour parler ?
- [ ] Personne ne regarde la caméra ; caméra qui ne va jamais chercher le vide ?
- [ ] Commence dès la 1re image, finit en plein mouvement ?
- [ ] Sans le son, on comprend qui fait quoi et pourquoi ?
