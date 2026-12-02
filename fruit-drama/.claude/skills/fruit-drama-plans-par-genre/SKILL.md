---
name: fruit-drama-plans-par-genre
description: Recettes de plans selon le genre de l'histoire (romance, comédie, drame familial, thriller/enquête, action/bagarre/sport, fantastique/magie, horreur, télé-réalité) — rythme, cadrages, mouvements, plans de coupe, ralentis, lumière et sons, pour que chaque série ait l'air d'un film de son genre.
---

# Plans par genre

Avant d'écrire les prompts d'une partie, identifier le genre dominant de CHAQUE scène (une partie peut mélanger romance + action) et appliquer la recette correspondante. Compléments : `fruit-drama-cinematographie` (règles générales), `fruit-drama-jeu-et-voix`, `fruit-drama-decors-ambiance`.

Rythme de base d'une partie (~1:01) : 8-10 clips dialogués + 4-6 plans de coupe muets (1,5-2 s chacun au montage, `garder: 2`). Plus le genre est intense, plus il y a de plans de coupe et plus ils sont courts.

---

## 💞 Romance
- **Rythme** : lent, plans longs (4-6 s), peu de coupes.
- **Plans** : deux-plans serré, gros plan sur les regards, plan par-dessus l'épaule en champ/contrechamp, travelling circulaire autour du couple.
- **Mouvements** : `slow circular tracking shot around the couple`, `slow push-in on their faces`.
- **Plans de coupe** : mains qui se frôlent, sourire en très gros plan, objet symbole (pendentif, lettre), lumières bokeh.
- **Lumière / son** : chaude, dorée, bokeh, paillettes ; silence ou chuchotements, petit carillon magique.

## 😂 Comédie / gag
- **Rythme** : rapide, coupe SEC juste après la chute.
- **Plans** : plan large fixe pour voir le gag en entier, puis `quick snap zoom` sur la réaction ; regard caméra (« face cam ») du personnage blasé.
- **Mouvements** : whip-pan entre deux personnages qui se chamaillent, zoom brusque.
- **Plans de coupe** : objet qui tombe, figurant choqué en arrière-plan, visage qui fait une grimace.
- **Lumière / son** : lumineux, couleurs saturées ; bruitages cartoon (boing, splash), silence gênant d'1 s avant la réplique drôle.

## 😢 Drame familial / émotion
- **Rythme** : posé, on laisse respirer les silences.
- **Plans** : gros plan sur les yeux qui se remplissent de larmes, plongée sur le personnage qui se sent petit, plan large qui isole un personnage seul dans le décor.
- **Mouvements** : `slow push-in` sur la réplique qui fait mal, `slow pull-back` pour laisser le personnage seul.
- **Plans de coupe** : photo de famille, larme qui tombe, main qui tremble, objet du passé.
- **Lumière / son** : bleutée, pluie sur la vitre, contre-jour ; battement de cœur, pluie.

## 🔎 Thriller / enquête / mystère
- **Rythme** : montée progressive, plans de plus en plus courts vers la révélation.
- **Plans** : contre-plongée sur le suspect, plan subjectif (on voit à travers les yeux de quelqu'un qui épie), insert sur l'indice, plan « caché » derrière un objet (à travers des étagères).
- **Mouvements** : `slow creeping dolly`, `rack focus` de l'indice vers le visage, zoom lent.
- **Plans de coupe** : indice en très gros plan (photo, tampon, écran), ombre qui passe, horloge, porte qui grince.
- **Lumière / son** : ombres dures, néons qui clignotent, lumière verte ou bleue froide ; nappe grave, tic-tac, « dun dun dunnn » sur la révélation.

## 🥊 Action / bagarre / sport / poursuite
- **Rythme** : très rapide, **un plan toutes les 1-2 s**, 6 à 10 plans de coupe dans la partie.
- **Plans** : plan large d'établissement (rue, ring, arène, parking), contre-plongée héroïque, très gros plan sur un visage qui crie, plan à hauteur du sol, plan subjectif du coup qui arrive.
- **Mouvements** : `handheld shaky camera`, `whip pan`, **ralenti** sur l'impact (`slow motion on the impact, then back to normal speed`), `quick crash zoom`, travelling qui suit la course.
- **Plans de coupe** : mains qu'on bande, gants qui se serrent, pieds qui glissent, sueur qui gicle au ralenti, public qui hurle, objet qui vole.
- **Lumière / son** : contraste fort, contre-jour, golden hour ou projecteurs ; impacts lourds, whoosh, foule, respiration, musique épique.
- **Règle** : 1 seule action principale par clip (le générateur rate les combats complexes) — enchaîner plusieurs petits clips plutôt qu'un long combat.
- **Grok Imagine (10 s)** : préférer 1 à 2 vrais clips COMBAT de 10 s par partie (3 en finale) à des combats morcelés en plans de coupe de 2 s : chorégraphie minutée « 0-3 s / 3-6 s / 6-8 s / 8-10 s », une action claire par temps et par perso, une caméra par temps, 2-3 cris courts max, clip gardé en entier (`duree: 10`, `entier: true` s'il y a des cris).

## ✨ Fantastique / magie / science-fiction
- **Rythme** : moyen, avec des plans « waouh » plus longs.
- **Plans** : plan très large sur le décor magique, gros plan sur l'objet qui s'illumine, contre-plongée sur la transformation.
- **Mouvements** : `slow rising crane shot`, `slow push-in` sur la lueur, rotation autour de l'objet.
- **Plans de coupe** : particules dorées, objet qui pulse comme un cœur, yeux qui reflètent la lumière.
- **Lumière / son** : lueurs colorées, rayons de lumière, poussière en suspension ; carillon magique, nappe aérienne, souffle.

## 👻 Horreur / frisson
- **Rythme** : lent puis sursaut brutal.
- **Plans** : plan large sombre avec un recoin vide, gros plan sur un visage qui écoute, quelque chose de flou à l'arrière-plan.
- **Mouvements** : `very slow dolly forward into the dark`, puis `sudden snap zoom`.
- **Plans de coupe** : porte entrouverte, lumière qui grésille, main qui sort de l'ombre, yeux dans le noir.
- **Lumière / son** : quasi-noir, une seule source de lumière ; silence total puis bruit soudain. Jamais gore.

## 📺 Télé-réalité
- **Rythme** : rapide, montage « confessionnal ».
- **Plans** : **confessionnal face caméra** (un personnage seul assis qui commente), plan large de la villa, zoom dramatique sur les réactions des autres.
- **Mouvements** : zoom rapide « soap opera » sur chaque réaction en série.
- **Plans de coupe** : notification de téléphone « J'AI UN MESSAGE », regards en coin, verre qui se brise.
- **Lumière / son** : couleurs pop, lumière vive ; « dun dun dunnn », sonnerie de message.

---

## Comment l'appliquer
1. Dans `partie-N.md`, noter le genre de chaque plan (colonne « genre »).
2. Écrire la ligne `CAMERA:` avec la recette du genre (ne jamais deux fois le même mouvement de suite).
3. Ajouter les plans de coupe du genre (prompts courts, muets, `No dialogue.`), notés `garder: 2` dans `prod-partie-N.md`.
4. Lumière et `Sound:` du genre dans chaque prompt.
