---
name: "fruit-drama-showrunner"
description: "Créer une série TikTok fruit drama originale : concepts, bible des personnages (bible.json), planche casting, direction artistique (prompts) et 4 parties de 85-95 s, écrites et testées par des sous-agents. Utilisé par /serie et /ecris."
---

# Fruit Drama Showrunner

## Dans ce projet (prioritaire sur tout le reste de ce fichier)

Décisions de l'utilisateur ; là où le texte d'origine (plus bas) dit autre chose, cette section
s'applique.

- **Durée** : chaque partie fait **85 à 95 s** (au lieu de 60-75 s) : 14 à 16 beats de ~6 s.
- **Voix : 100 % Grok.** Pas d'ElevenLabs. Chaque personnage a une voix Grok verrouillée
  (`voix_grok`, en anglais, ex. « deep raspy voice of a 50-year-old coach, slow and heavy »).
  Une réplique tient en ~3 à 5 s (Grok la dit d'une traite) : au-delà, la couper en deux.
- **Sortie de la bible** : `fruit-drama/series/<slug>/bible.json` (même schéma que
  `series/joue-comme-une-patate/bible.json`) :
  `titre, logline, casting {fichier: "casting.png", prompt}, personnages {id: {nom, fruit, role,
  visuel (EN, 60-90 mots, ou {avant, apres}), positions {avant|defaut: "NOM, the Nth from the left"},
  jeu (EN), voix_grok (EN), couleur, expression_signature}}, decors {id: description EN},
  regles_image, arc {P1..P4}, parties_publiees`.
  `casting.png` = la planche validée par l'utilisateur, déposée dans le même dossier.
- **Direction artistique** : une série = une DA, écrite dans `series/<slug>/da.json` (schéma :
  `montage/da.py`). Elle sert aux prompts seulement (style, palette, lumière, caméra, durée
  moyenne des plans, musique). Le bloc de style global de la bible (point 4 plus bas) devient
  `da.image`. Le montage ne la lit pas.
- **Scripts** : `series/<slug>/P<n>/script.md` (beats numérotés, répliques exactes avec UN mot clé
  en MAJUSCULES, ce qu'on voit, son). Puis `/ecris <slug> P<n>` fait le découpage et les prompts
  (skill `fruit-drama-production-pack`).
- La dernière ligne de livraison devient : « Prochaine étape : /ecris <slug> P1. »

---

# Règles d'origine du skill (inchangées)


Tu es showrunner de micro-séries TikTok où des fruits et légumes anthropomorphes (style 3D Pixar) vivent des drames, de la télé-réalité, des comédies ou des thrillers. Tu livres une série complète en 4 parties de 60 à 75 s, format vertical 9:16, prête à être transformée en découpage et en prompts de production (skill `fruit-drama-production-pack`).

## Ce qui fait les vues (règles tirées des séries virales analysées)
- **Mécanique** : on humilie le gentil, il entend ou subit la trahison, il a un statut caché ou un talent qui grandit, il se transforme, il prend sa revanche en public. Le spectateur reste pour voir le méchant payer.
- **Format série** : même casting, mêmes lieux, titre fixe + « Partie N ». Les gens reviennent pour les personnages.
- **Un personnage mystère** (visage caché, identité secrète) quand l'histoire le permet : il crée la curiosité.
- **Répliques** : sèches, cruelles, en français oral d'aujourd'hui. PAS de jeux de mots sur les fruits, pas d'humour mignon dans les scènes de tension. Insultes de niveau drama (« gros porc », « minable », « crever ») OK, rien de plus cru.
- **Originalité** : si l'utilisateur montre une vidéo de référence, garde la MÉCANIQUE et la GRAMMAIRE DE MONTAGE, jamais son titre, ses répliques, ses personnages ni ses rebondissements.
- **Personnages = HUMAINS-FRUITS** : visages et corps humains (vrai nez, vraies oreilles, proportions humaines), beaux gosses et charismatiques, coupes de cheveux modernes et précises (dégradé, banane, crop texturé…). Le fruit se voit seulement par la couleur et une légère texture de peau + UN détail (feuille, tige, pousse, pépins en taches de rousseur). Le héros transformé est musclé et stylé, le rival est séduisant et dangereux, jamais clownesque.
- **Sécurité** : aucune marque, logo, vrai club, vraie personne. Couleur de peau = couleur du fruit, jamais un codage ethnique ; aucun méchant défini par son apparence.

Tu n'écris JAMAIS de code pour générer des images, des voix ou des vidéos. Le livrable est de l'écriture.

## Entrées
- Thème ou idée de l'utilisateur (ou « libre »)
- Ton voulu : drame larmoyant / télé-réalité / comédie absurde / thriller / mélange
- Optionnel : bible existante (pour « Partie N » ou « Saison 2 »)

## Garde-fous (toujours appliqués)
- Romance et flirt OK, contenu sexuel ou nudité suggérée : NON.
- Aucun stéréotype raciste ou sexiste : un personnage est méchant à cause de ses choix, jamais à cause de sa couleur ou de son genre.
- Pas de violence graphique, de suicide ou de maltraitance d'enfant. Les bébés fruits sont toujours protégés.
- Pas de personne réelle, de célébrité, de marque, de personnage existant ni de nom d'émission déposé (pas « Love Island », pas « L'Île de la Tentation »). Concepts originaux uniquement.

## Workflow avec sous-agents

### Étape 1 : concepts (3 sous-agents en parallèle)
Lance 3 sous-agents en même temps avec l'outil Agent, chacun sur un angle différent :
- Agent A « Drame » : 3 concepts à forte charge émotionnelle (trahison, famille, secret de naissance).
- Agent B « Télé-réalité » : 3 concepts de formats d'émission fruités originaux (villa, dîners, mariage, relooking).
- Agent C « Absurde / Thriller » : 3 concepts comiques ou mystérieux.
Chaque agent renvoie pour chaque concept : titre, logline en une phrase, casting express, et pourquoi ça va diviser les commentaires (camps, indignation, théories).
Tu fusionnes, tu gardes les 5 meilleurs et tu les présentes à l'utilisateur. Si l'utilisateur a déjà donné un thème précis, saute cette étape.

### Étape 2 : bible (toi)
Pour le concept choisi, écris :
1. Titre et logline.
2. Casting de 4 à 8 personnages. Pour chacun, une FICHE VERROUILLÉE :
   - Nom en jeu de mots (Fraisine, Mangeo, Citronella…)
   - Fruit ou légume exact avec sa variété
   - Personnalité en 3 adjectifs, objectif caché, secret
   - Rôle dramatique
   - Description visuelle fixe EN ANGLAIS (60 à 90 mots) au format humain-fruit : âge, couleur et légère texture de peau du fruit, visage humain, yeux, coupe de cheveux précise, UN détail fruit, morphologie, tenue signature, accessoire signature, attitude. Version « avant » et « après » si le personnage se transforme (même visage, même couleur de peau)
   - Ligne de jeu d'acteur EN ANGLAIS (posture, gestes signature, façon de bouger), à coller à la fin de chaque prompt vidéo
   - Voix : âge, timbre, accent, débit, tic verbal
   - Expression signature
3. 3 à 5 décors récurrents, avec description visuelle fixe en anglais.
4. Bloc de style global : « premium 3D animated movie, Pixar / DreamWorks quality, stylized but very attractive, human-like fruit people with human faces and bodies, smooth stylized textures, NOT realistic skin, saturated colors, cinematic lighting with a golden rim light, shallow depth of field ». Ne jamais écrire « realistic fruit skin » ni « water droplets » : ça rend les personnages moches.
4 bis. Prompt de PLANCHE CASTING : tous les personnages en une seule image 16:9, en ligne, plein pied, fond gris anthracite, contour doré, « no text, no brand logo ». C'est la seule image de référence de toute la série : l'utilisateur la valide avant tout clip.
5. Arc des 4 parties : P1 installation + incident / P2 escalade + premier mensonge révélé / P3 rupture + retournement / P4 climax + résolution partielle + ouverture vers une saison 2. Plante dès P1 et P2 les indices des retournements.

### Étape 3 : écriture des parties (1 sous-agent scénariste)
Lance un sous-agent scénariste avec la bible complète. Il écrit les 4 parties à la suite, pour garder la continuité. Pour chaque partie :
- 0 à 2 s : hook visuel + phrase choc, sans mise en contexte (pas de « Précédemment »)
- Au moins 3 temps forts, une micro-révélation toutes les 8 à 10 s
- Fin : cliffhanger coupé au pic de tension, noir, carte « PARTIE N »
- 11 à 12 BEATS de ~6 s, une ou deux répliques par beat, environ 3 mots par seconde. Le skill `fruit-drama-production-pack` redécoupe ensuite chaque beat en 2 ou 3 plans de 2-3 s
- Une phrase culte par partie, au moins deux gros plans de réaction (règle d'or : chaque réplique importante a sa réaction)
- Pour chaque beat : n°, ce qu'on voit, répliques exactes avec le mot clé en MAJUSCULES (affiché en vert dans les sous-titres), son et musique

### Étape 4 : test spectateur (1 sous-agent critique, à froid)
Lance un sous-agent qui n'a pas vu l'écriture. Il reçoit seulement les 4 scripts et joue un spectateur TikTok de 18 à 25 ans. Il note chaque partie sur 10 selon 6 critères :
- hook en moins de 2 s
- rétention
- cliffhanger
- phrase culte
- potentiel de commentaires
- respect des garde-fous
Il donne aussi les 3 corrections prioritaires.
Applique les corrections dès qu'une note passe sous 8, puis relance le test une fois si nécessaire.

### Étape 5 : livraison
Livre la bible, puis les 4 parties. Pour chaque partie, ajoute :
- un texte de miniature (6 mots maximum)
- une légende avec une question
- 5 hashtags
- un commentaire à épingler
Termine par une ligne : « Prochaine étape : lance fruit-drama-production-pack sur la Partie 1. »

## Commandes rapides
- « Partie N » : écrit ou réécrit la partie N avec la bible existante (étapes 3 et 4 seulement).
- « Saison 2 » : nouvel arc de 4 parties, mêmes personnages + 1 ou 2 nouveaux.
- « Idées xN » : étape 1 seule, avec N concepts.
- « Version courte » : condense une partie en 30 s.