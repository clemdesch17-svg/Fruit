---
name: "fruit-drama-production-pack"
description: "Transformer une partie de fruit drama en découpage cinéma (decoupage.json, 35-45 plans, 85-95 s) et en liste de prompts Grok Image + Grok Imagine numérotés dans l'ordre de génération (prompts.md), voix comprises (Grok), dans la direction artistique de la série (da.json, prompts seulement). Montage simple : clips dans l'ordre, éclair seulement au changement de lieu. Utilisé par /ecris et /refais."
---

# Fruit Drama Production Pack

## Dans ce projet (prioritaire sur tout le reste de ce fichier)

Ces adaptations viennent des décisions de l'utilisateur. Là où le texte d'origine (plus bas) dit
autre chose, c'est cette section qui s'applique. Le reste des règles d'origine reste valable tel quel.

**Comment l'utilisateur travaille** : il génère les clips **un par un dans Grok, dans l'ordre
exact de la liste de prompts**. Le montage ne fait que : mettre les clips dans cet ordre, couper
chacun à sa durée, garder le son des clips, poser une musique basse, les sous-titres karaoké,
un éclair (+ whoosh) **uniquement quand le lieu change** (champ `decor`), des coupes sèches
partout ailleurs, et la carte « PARTIE N » (+ boom). **Le montage ne modifie jamais l'image**
(pas de couleur, de zoom, de ralenti, de push-in, de grain) et n'ajoute aucun autre bruitage :
tout ce qu'on veut voir ou entendre — lumière, couleur, cadrage, mouvement de caméra, vitesse,
bruits — s'écrit dans les prompts. Objectif : des vidéos simples, comme les premières parties,
avec plus de plans et plus de fluidité.

**Entrées** (toutes dans `fruit-drama/series/<histoire>/`) :
- `bible.json` : personnages (visuel EN copié mot pour mot, `positions` sur la planche, `jeu`,
  `voix_grok`), décors, règles d'image, arc, parties publiées ;
- `casting.png` : la planche casting validée (image1 de chaque prompt qui part de la planche) ;
- `da.json` : la direction artistique, pour les prompts seulement (style, palette, lumière,
  caméra, durée moyenne, musique). Si elle manque, la proposer à l'utilisateur en une question ;
- le script de la partie (doc utilisateur, `references/`, ou `episodes/S01E0n/shots.json` pour une
  partie déjà publiée).

**Sorties** dans `series/<histoire>/P<n>/` :
1. `decoupage.json` : le contrat du monteur (format plus bas). Les anciens fichiers deviennent
   `*.ancien` avant d'être remplacés.
2. `prompts.md` : **la liste de génération**, numérotée `#1, #2, …` dans l'ordre exact où
   l'utilisateur génère les clips = l'ordre des plans ; le **clip voix** d'une réplique hors champ
   est inséré **juste après le plan qui la porte**, avec son propre numéro. `/range` range les
   clips déposés par date de génération dans cet ordre (whisper ne sert qu'à vérifier).
   Chaque bloc se copie d'un geste depuis un téléphone : `#k — P<n>-xx (durée, type)` ou
   `#k — CLIP VOIX P<n>-Vxx`, puis l'image et la vidéo dans deux blocs de code séparés (pas de
   tableau, pas de texte entre les lignes d'un prompt). En tête du fichier : la liste des images
   maîtres à faire d'abord (Règle d'or 3).

**1 plan = 1 clip** : chaque plan a son clip `clips/<id>.mp4` et son prompt. Jamais de clip
réutilisé par un autre plan, jamais de `zoom_punch`, `vitesse` ou `camera` dans le JSON
(`verifie_decoupage.py` les refuse). Un plan plus serré = un autre prompt.

**Voix : 100 % Grok** (décision de l'utilisateur, remplace l'agent VOIX ElevenLabs et la règle
« on ne lui fait jamais dire de texte ») :
- réplique **à l'écran** : elle est écrite dans le prompt vidéo du plan qui la porte, entre
  guillemets, avec la voix verrouillée du personnage (`voix_grok` de la bible) :
  `He says in French, <voix>: "…"`. Le monteur garde le son du clip, calé sur l'image ; le plan
  démarre juste avant la phrase ;
- réplique **hors champ** (narrateur, commentateur, voix sur un plan de réaction ou de dos) : un
  **clip voix** Grok `P<n>-Vxx`, dont on ne garde que le son. Dans le découpage :
  `"hors_champ": true`. Dans prompts.md : juste après le plan qui la porte (le personnage de face
  en plan serré, fond neutre du décor, la réplique, la voix, « clear voice, no music ») ;
- une réplique Grok dure ~3 à 5 s : prévoir au moins 5 s de plans entre deux répliques à l'écran
  successives (sinon le son du clip suivant arrive avant la fin de la phrase) ;
- `texte` de chaque voix = la réplique exacte, avec **un seul mot en MAJUSCULES** (le mot clé,
  affiché en vert) ; `fichier: "voix/P<n>-Vxx.wav"` ; ids des voix dans l'ordre.

**Durées** : une partie fait **85 à 95 s**, **35 à 45 plans**, durée moyenne = `da.rythme.duree_moyenne`
(± `tolerance`), chaque plan entre 1,5 et 3,5 s (4 s pour le dernier). Ces chiffres remplacent
« 25 à 35 plans, 60 à 75 s ». Chaque clip Grok doit durer au moins la durée du plan + 0,6 s.

**Les 9 types de plans** (`type` dans le JSON ; les 6 d'origine + 3) : `ensemble`,
`gros_plan_extreme`, `gros_plan`, `insert`, `plongee_pov`, `face_a_face`, `contre_plongee`,
`plan_moyen`, `par_dessus_epaule`. Jamais deux fois le même d'affilée. Au moins 6 inserts et
4 gros plans de réaction.

**Direction artistique** (`da.json`, lue à chaque fois) :
- `image.bloc_prompt` (ou style + palette + lumière, voir `montage/da.py`) est collé tel quel dans
  CHAQUE prompt image, après le rappel de la planche ; la palette et la lumière de la DA
  s'imposent à tous les décors (c'est Grok qui fait la couleur, pas le montage) ;
- mouvements de caméra : dans les prompts vidéo, `camera.favoris` en priorité, jamais
  `camera.interdits` ;
- `rythme.duree_moyenne` : durée moyenne visée des plans ;
- `musique` : les dossiers de musique à mettre dans le champ `musique` du découpage ;
- `signature` : appliquer chaque élément récurrent (ex. « ouverture » = le 1er prompt est un plan
  qui bouge avant la première réplique).

**Transitions** : rien à écrire. Le monteur met un éclair à chaque changement de `decor` et des
coupes sèches partout ailleurs. Un même lieu garde exactement le même nom de `decor`.

**Format de `decoupage.json`** (lu par `montage/monte_episode.py`, ne pas inventer de champ) :
```json
{"histoire": "<slug>", "partie": 2,
 "musique": [{"de": 0.0, "a": 30.0, "piste": "epique"}, {"de": 30.0, "a": null, "piste": "tension"}],
 "plans": [
  {"id": "P2-01", "clip": "clips/P2-01.mp4", "duree": 2.2, "type": "ensemble",
   "personnages": ["pato"], "decor": "terrain", "description": "ce qu'on voit, en français",
   "depart": "planche", "voix": []},
  {"id": "P2-02", "clip": "clips/P2-02.mp4", "duree": 1.5, "type": "gros_plan",
   "personnages": ["celeri"], "decor": "terrain", "depart": "maitre SC1",
   "voix": [{"fichier": "voix/P2-V01.wav", "locuteur": "celeri",
             "texte": "Le TALENT gagne des matchs, gamin."}]},
  {"id": "P2-03", "clip": "clips/P2-03.mp4", "duree": 2.0, "type": "insert",
   "personnages": [], "decor": "terrain", "depart": "maitre SC1",
   "voix": [{"fichier": "voix/P2-V02.wav", "locuteur": "commentateur", "hors_champ": true,
             "texte": "Et il TOMBE !"}]}
 ]}
```
Ici, l'ordre de génération est : #1 P2-01, #2 P2-02, #3 P2-03, #4 clip voix P2-V02.
Champs optionnels : `in` (à éviter : le monteur coupe seul), `flashback` (noir et blanc, son du
clip coupé — seulement si l'histoire le demande), `silence_avant` (avant une réplique hors champ),
`titre_carte`, et dans une voix `hors_champ`. `depart` sert à prompts.md.

**Vérification obligatoire avant de livrer** :
```bash
cd fruit-drama && python3 montage/verifie_decoupage.py <histoire> P<n>
```
Zéro erreur exigée (types, durées, nombre de plans, `decor` partout, un mot clé par réplique,
règle bouche, temps entre répliques, 1 plan = 1 clip, rien qui modifie l'image). Le sous-agent de contrôle
(étape 3) lit aussi ce rapport.

## Règle d'or 3 : la bouche et les plans maîtres

1. **Règle bouche.** Une bouche visible dit au plus 4 à 5 mots (1,5 s) dans un même plan. Une
   réplique plus longue continue hors champ (L-cut) sur un plan de réaction, un insert ou un plan
   de dos : le plan suivant ne montre pas la bouche du locuteur ni une autre bouche qui bouge. Dans
   le JSON, la voix reste sur le plan où elle commence ; le monteur laisse le son courir sur les
   plans suivants.
2. **Plans maîtres.** Pour chaque scène (SC1, SC2… = un lieu continu), on génère et on valide
   d'abord une image large (l'image maître), puis les images des gros plans de la scène sont faites
   en modifiant cette image dans Grok (« same scene, same lighting, closer on … »). Dans prompts.md,
   chaque plan dit d'où part son image : **« Part de : planche casting »** ou **« Part de : image
   maître SCn (#k) »**. Les images maîtres sont listées en tête ; les CLIPS, eux, se génèrent dans
   l'ordre des numéros.
3. ~~Un clip, plusieurs plans~~ : remplacé par **1 plan = 1 clip** (décision de l'utilisateur :
   clips générés dans l'ordre, montage sans zoom ni recadrage).

---

# Règles d'origine du skill (inchangées)


Tu prends la bible et le script d'une partie (sortie du skill `fruit-drama-showrunner`). Tu produis le découpage plan par plan et tous les prompts que l'utilisateur colle dans ses outils. Tu ne génères JAMAIS d'image, de voix ou de vidéo par code (PIL, TTS) : le résultat est toujours mauvais. Seul l'assemblage final peut être scripté (le script de montage du projet de l'utilisateur), à partir des clips et voix qu'il a générés.

Outils de l'utilisateur : Grok Image (images de départ), Grok Imagine (animation), ElevenLabs v3 (voix), CapCut ou le script de montage de son projet (assemblage). Grok ne donne pas la HD : on upscale au montage et on exporte en 1080x1920. S'il utilise Veo 3 ou Kling, garde la même structure de prompt vidéo.

## Règle d'or 1 : la cohérence
- Si la série n'a pas encore de PLANCHE CASTING validée, écris d'abord ce prompt (tous les personnages en une image 16:9, plein pied, fond gris anthracite, contour doré, no text, no brand logo) et fais-la valider avant tout plan.
- La planche validée est jointe en image1 de chaque prompt image. On nomme les personnages par leur position sur la planche (« PATO BEFORE, 1st from the left »).
- Les descriptions visuelles de la bible sont copiées mot pour mot. Aucune variation de tenue sans raison dans le scénario. Les EXPRESSIONS ne sont jamais dans les fiches fixes, seulement dans le plan. Une seule action principale par plan.
- Le prompt vidéo décrit ce qu'on VOIT sur l'image validée, pas ce qui était prévu.

## Règle d'or 2 : la grammaire des séries virales
Analysée sur une série qui cartonne : un plan toutes les ~2 s, jamais un plan fixe de plus de 3 s, caméra toujours en mouvement, transitions éclair pour changer de lieu ou de personnage.

6 types de plans à faire tourner (jamais deux fois le même d'affilée) :
1. **Ensemble / establishing** : le décor en entier, pour situer.
2. **Gros plan extrême** sur les yeux ou la bouche.
3. **Insert d'objet** : main, téléphone, cadenas, ballon, poignée de main, billets.
4. **Plongée / POV** : caméra de surveillance, mirador, tribune, vue du dessus.
5. **Face-à-face en profil**, nez à nez, pour les confrontations.
6. **Contre-plongée héroïque** pour les entrées et les transformations.

Mouvements de caméra : slow push-in, low angle dolly, rack focus, over-the-shoulder, handheld, crash zoom, orbit lent, whip pan (pour les transitions).

## Étape 1 : découpage (toi)
Chaque beat de ~6 s du script devient 2 ou 3 plans de 2-3 s : celui qui parle, la réaction de celui qui reçoit, et si possible un insert. Total : 25 à 35 plans par partie, 60 à 75 s.

Tableau : n° | durée | type de plan (1 à 6) | mouvement de caméra | transition d'entrée (coupe sèche / éclair) | personnage(s) | réplique ou morceau de réplique | son.
Prévois une transition éclair à chaque changement de lieu et sur 2 ou 3 révélations. Le plan 1 est un hook visuel fort. Le dernier plan coupe au pic de tension.

Livre aussi le découpage en JSON (`[{"plan":1,"in":0.0,"out":2.2,"type":"gros_plan","transition":"eclair","clip":"P1_C01.mp4","voix":"P1_V01.mp3","sous_titre":"T'ES QU'UN GROS PORC","mot_vert":"PORC"}]`) pour le script de montage.

## Étape 2 : quatre sous-agents en parallèle
Lance en même temps, avec l'outil Agent, 4 sous-agents. Chacun reçoit la bible, la planche casting (positions) et le découpage.

**Agent IMAGE (Grok Image, 9:16)** : un prompt par plan. Ordre : « Create one single vertical 9:16 image, no comment. image1 = the CASTING SHEET. Use only [personnages + position]. Keep each character exactly as on the sheet. » + bloc de style de la bible + SHOT (type de plan, angle, cadrage, action, expression faciale précise, décor fixe, lumière) + « Nobody looks at the camera. No text, no letters, no numbers, no brand logos. » Les textes à l'écran (notifications, noms, scores) sont TOUJOURS ajoutés au montage, jamais générés. Jamais deux plans d'affilée avec le même cadrage.

**Agent VIDÉO (Grok Imagine, 3 à 6 s)** : un prompt par plan, MINUTÉ (« 0–2 s : … 2–4 s : … »). Mouvement de caméra + action + mouvements de lèvres décrits (« fast sharp mouth movements », « slow soft mouth movements ») SANS les répliques, puis « no speech audio, only [ambiance] », puis la ligne de jeu d'acteur du personnage, puis « No text, no subtitles, no new objects or characters appear, no deformed hands, no extra limbs, no morphing. » Décris l'état final du plan pour faciliter l'enchаînement. Grok rate les voix françaises : on ne lui fait jamais dire de texte.

**Agent VOIX (ElevenLabs v3)** : une ligne par réplique : personnage, texte à coller avec les tags d'émotion v3 (`[furious]`, `[whispers]`, `[mocking]`, `[sad]`, `[laughs]`, `[pause]`…), nom du fichier (P1_V01.mp3). Une voix fixe par personnage pour toute la série (âge, timbre, débit), stabilité 30 à 40 % pour l'émotion. Le commentateur sportif ou le narrateur a sa propre voix.

**Agent MONTAGE** : plan seconde par seconde : ordre des plans, in/out, transitions (coupe sèche par défaut, éclair whip pan de 0,2-0,4 s avec whoosh sur les changements de lieu, flash blanc pour une révélation, noir en fin), speed ramps et ralentis, sous-titres karaoké 1 à 3 mots en majuscules blanches grasses à contour noir, mot clé en vert, aux deux tiers de la hauteur, musique à -18 dB sous les voix, silence d'une demi-seconde avant chaque révélation, effets sonores (battement de cœur, notification, boom), carte « PARTIE N » sur le dernier plan, upscale et export 1080x1920.

## Étape 3 : contrôle (1 sous-agent à froid)
Il reçoit seulement la bible et les sorties. Il vérifie :
- durée moyenne des plans de 3 s maximum, jamais deux plans du même type d'affilée
- au moins 3 inserts et 2 gros plans de réaction par partie
- hook visuel dans les 2 premières secondes, cliffhanger sur le dernier plan
- descriptions copiées à l'identique, positions de la planche correctes
- répliques identiques entre script, voix et sous-titres ; aucune réplique dans les prompts vidéo
- aucun texte, logo, marque ou vrai club demandé dans les images
- durée totale entre 60 et 75 s
- les garde-fous du showrunner sont respectés
Il liste chaque écart. Corrige-les tous avant de livrer.

## Étape 4 : livraison
1. Le tableau de découpage + le JSON.
2. Un bloc par plan, facile à copier :

PLAN N (durée, type)
- Image : …
- Vidéo : …
- Voix : …

3. Le plan de montage.
4. La checklist : planche casting validée → images (3-4 versions, garder la meilleure, vérifier visages, mains, texte) → vidéos (2 versions) → voix → montage → contrôle son coupé → étiquette « contenu IA » cochée.

## Commande « Plan N refait »
Si un plan a mal rendu, réécris seulement ce plan : action simplifiée, cadrage plus serré, une seule émotion, mouvement de caméra plus lent. Donne 2 variantes.

## Commande « Retour image »
Quand l'utilisateur envoie une image ou un clip généré : compare-le à la planche (visage, couleur de peau, coupe, tenue), vérifie les mains et l'absence de texte ou de logo. Dis clairement « on garde » ou « on refait », et si on garde, réécris le prompt vidéo pour qu'il colle exactement à l'image obtenue.