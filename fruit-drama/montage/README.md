# Chaîne de montage automatique — séries TikTok fruit drama

Une histoire = 4 parties de 85–95 s en 9:16. Le montage reproduit la grammaire « TRAPPED » :
un plan toutes les ~2 s, une caméra toujours en mouvement, 9 types de plans qui tournent,
des inserts, des transitions éclair et des sous-titres karaoké avec un mot vert.

## Le circuit complet

| Étape | Qui | Sortie |
|---|---|---|
| 0. Série | `/serie <idée>` puis `/da <histoire>` | `bible.json`, `casting.png`, `da.json` |
| 1. Script | `/ecris` (skill showrunner) | `P<n>/script.md` |
| 2. Découpage | `/ecris <histoire> P<n>` ou `/refais` (skill production-pack) | `series/<histoire>/P<n>/decoupage.json`, vérifié par `verifie_decoupage.py` |
| 3. Prompts | idem | `P<n>/prompts.md` : Grok Image + Grok Imagine par plan (répliques comprises) + clips voix |
| 4. Génération | toi | clips Grok de plan (avec leur son) + « clips voix » Grok pour les répliques hors champ |
| 5. Voix | — | **toutes les voix viennent du son des clips Grok** (pas d'ElevenLabs) |
| 5b. Rangement | moi : `/range <histoire> P<n>` | fichiers renommés + planche de vérification |
| 6. Montage | moi : `monte <histoire> P<n>` | `export/P<n>_final.mp4` |
| 7. Contrôle | moi, automatique | `export/P<n>_rapport.md` + `P<n>_planche.jpg` |

Commande dans Claude Code : **`/monte joue-comme-une-patate P3`** (ou dire « monte joue-comme-une-patate P3 »).
À la main :
```bash
cd fruit-drama
python3 montage/monte_episode.py joue-comme-une-patate P3        # monte puis contrôle
python3 montage/monte_episode.py joue-comme-une-patate P3 --forcer   # malgré les erreurs de grammaire
python3 montage/controle_episode.py joue-comme-une-patate P3     # contrôle seul
```

## Rangement automatique : `/range <histoire> P<n>`
Dépose tout en vrac dans `fruit-drama/inbox/` (ou joins les fichiers au message) : clips Grok
(clips de plan et clips voix, noms quelconques), `decoupage.json`, zips (les dates d'origine y
sont gardées).
```bash
python3 montage/range_episode.py <histoire> P<n>                       # range + planche de vérification
python3 montage/range_episode.py <histoire> P<n> --decaler P3-12 --de 1  # un plan n'a pas de clip
python3 montage/range_episode.py <histoire> P<n> --echanger P3-05 P3-06
python3 montage/range_episode.py <histoire> P<n> --version P3-05 v1     # impose la version gardée
python3 montage/range_episode.py <histoire> P<n> --pour P3-05           # clip refait = nouvelle version
python3 montage/range_episode.py <histoire> P<n> --placer "<clip>" P3-09
python3 montage/range_episode.py <histoire> P<n> --voix "<son déposé>" P3-V07   # son audio à rattacher
python3 montage/sons_cc0.py                                             # banques vides → Freesound CC0
```
- **Ordre de génération** : tu génères les clips un par un dans l'ordre de `prompts.md`
  (chaque plan, puis le clip voix de sa réplique hors champ). Les clips sont rangés par date
  dans cet ordre : le n-ième clip va au n-ième prompt encore sans clip. Plus de clips que de
  prompts libres → les clips consécutifs à la 1re image presque identique sont des versions
  (`P3-05_v1`, `_v2`).
- **Vérification à l'écoute** : le son de chaque clip est transcrit (faster-whisper, en cache dans
  `rangement.json`). Réplique prévue reconnue → son taux ; réplique d'un AUTRE prompt entendue →
  « ⚠ ordre de génération décalé ? » avec la commande pour corriger (`--echanger`, `--decaler`,
  `--placer`, qui marchent aussi sur les clips voix `P3-V07`).
- **Version gardée** : d'abord la réplique la mieux dite (taux de mots reconnus), puis
  mouvement + netteté.
- **`voix.json`** : la source de chaque réplique.
  - `"source": "clip"` : le son du clip du plan, avec le début et la fin de la phrase dans le clip.
    Au montage, ce son est calé sur l'image (synchro native) : aucun fichier voix.
  - `"source": "voix"` : `voix/<id>.wav`, son du clip voix coupé avant et après la phrase,
    passe-haut 70 Hz, débruitage léger (`afftdn` 10 dB).
- **Taux de mots reconnus** par voix dans le rapport, **🔴 sous 85 %** avec les mots non reconnus :
  un mot probablement écorché par Grok → régénérer le clip. Les chiffres (« 15 » ↔ « quinze ») et
  les pluriels muets (« gamin » ↔ « gamins ») ne sont pas comptés comme des erreurs.
- Les originaux restent dans `P<n>/bruts/` et `P<n>/voix_brutes/` ; l'état est dans `P<n>/rangement.json`.
- Sons : `assets/CREDITS_sons.csv` liste la source et la licence CC0 de chaque son téléchargé.

## Direction artistique : `series/<histoire>/da.json`
Chaque série a sa DA (schéma complet et commande `/da` : `.claude/skills/direction-artistique/SKILL.md`).
Clés absentes = défauts de `montage/da.py`.
- **Écriture** (`/ecris`, `/refais`) : bloc image dans chaque prompt (style, palette, lumière),
  caméra favorite / interdite, rythme, transitions, musique et sons signature écrits dans le
  découpage, signature.
- **Montage : seulement les textes** — sous-titres (police, taille, couleurs, position, animation
  pop / fondu / glisse, mot clé coloré par personnage) et carte de fin (« PARTIE {n} », couleur,
  police). **La DA ne modifie jamais l'image** : aucun étalonnage, aucun filtre.
  Transition hors DA = erreur de grammaire ; rythme et éclairs contrôlés selon la DA.
```bash
python3 montage/da.py <histoire>                                   # DA lue (bloc image, sous-titres)
python3 montage/da.py <histoire> --da <fichier> --prompt-test --persos pato celeri --decor terrain
python3 montage/extrait_da.py <histoire> --da <fichier> --sortie <mp4>   # extrait monté de ~10 s
python3 montage/verifie_decoupage.py <histoire> P<n>               # découpage avant tournage
```

## Arborescence
```
fruit-drama/
  series/<histoire>/
    bible.json                 personnages (visuel, positions sur la planche, jeu, voix Grok), décors, arc
    da.json                    direction artistique de la série
    da/propositions/           propositions de /da (json, prompt image, extrait, comparaison)
    casting.png
    P1/ … P4/
      decoupage.json           fourni par le créatif
      clips/   P3-01.mp4 …     vidéos Grok
      voix.json                source de chaque réplique (écrit par /range)
      voix/    P3-V07.wav …    répliques hors champ, extraites des clips voix Grok
      overlays/ build/          générés (build/ n'est pas versionné)
      export/  P3_final.mp4, P3_rapport.md, P3_planche.jpg
  assets/
    sfx/{whoosh,boom,heartbeat,crowd,impact,notification}/    banque libre de droits
    musique/{tension,epique,triste,victoire}/
    polices/   Anton-Regular.ttf, BebasNeue-Regular.ttf
    modeles/   sous_titres.ass, score.ass, notification.ass, horloge.ass, carte_partie.ass
  montage/     monte_episode.py, controle_episode.py, grammaire.py, alignement.py, commun.py,
               da.py, extrait_da.py, verifie_decoupage.py, range_episode.py
```

## Format `decoupage.json`
```json
{
  "histoire": "joue-comme-une-patate", "partie": 3, "titre_carte": "PARTIE 3",
  "fin": {"noir": 0.6, "carte": 1.2, "sfx": "boom"},
  "musique": [{"de": 0.0, "a": 24.0, "piste": "tension"},
              {"de": 24.0, "a": null, "piste": "epique/02.mp3"}],
  "plans": [{
    "id": "P3-01", "clip": "clips/P3-01.mp4", "duree": 3.0,
    "in": null, "out": null,
    "type": "ensemble", "transition_entree": "coupe",
    "flashback": false, "silence_avant": 0.0,
    "voix": [{"fichier": "voix/P3-V01.wav", "locuteur": "commentateur", "hors_champ": true,
              "texte": "Le CLASICO des jeunes !", "debut_dans_plan": null, "echo": false}],
    "sfx": [{"categorie": "crowd", "debut_dans_plan": 0.0, "gain_db": -10}],
    "overlay": null
  }]
}
```
| Champ | Valeurs |
|---|---|
| `duree` | **obligatoire**, durée à l'écran : 1,5–3,5 s (4 s pour le dernier plan) |
| `clip` | `clips/<id>.mp4` : **1 plan = 1 clip**, généré dans l'ordre de prompts.md |
| `in` / `out` | `null` = début du clip (ou de la réplique à l'écran) ; sinon `in` en secondes dans le clip |
| `type` | `ensemble`, `gros_plan_extreme`, `gros_plan`, `insert`, `plongee_pov`, `face_a_face`, `contre_plongee`, `plan_moyen`, `par_dessus_epaule` — jamais deux fois de suite |
| `transition_entree` | `coupe`, `eclair`, `flash_blanc` (`noir` interdit : réservé à la fin) ; le 1er plan est en `coupe` |
| `flashback` | `true` = le son du clip est coupé (clip repris d'une autre partie) ; l'image n'est pas modifiée |
| `silence_avant` | silence voulu avant la 1re voix du plan (ex. 0.5 avant une révélation) |
| `voix[].texte` | texte **sans balises d'émotion** ; **un seul** mot en MAJUSCULES = le mot vert (« Un-ZÉRO » : seule la partie en majuscules est verte) |
| `voix[].fichier` | `voix/<id>.wav` : l'id de la réplique (`P3-V07`) est le nom sans extension |
| `voix[].hors_champ` | `true` = réplique dite par quelqu'un qu'on ne voit pas → « clip voix » Grok ; absent = déduit (`locuteur` absent de `personnages` → hors champ) ; sinon la réplique est dans le son du clip du plan |
| `voix[].debut_dans_plan` | `null` = automatique (0,15 s après le début du plan, ou J-cut 0,2 s avant) |
| `voix[].echo` | `true` = réverb légère et -6 dB |
| `sfx[]` | `categorie` (tirée au hasard dans `assets/sfx/<categorie>/`) ou `fichier` |
| `overlay` | `null`, `{"modele": "score"|"notification"|"horloge", "texte": "2-2"}` (+ `debut_dans_plan`, `duree`) |
| `musique[].piste` | un dossier (`tension`) → piste au hasard, ou un fichier (`epique/02.mp3`) ; `a: null` = jusqu'à la coupe finale |

Une voix peut être plus longue que son plan : elle déborde sur les suivants (L-cut) et les
sous-titres suivent la voix. Seul un chevauchement entre deux voix est signalé.

## Ce que fait le montage
- **Coupe** : les clips dans l'ordre, chacun coupé à sa `duree` : depuis 0,3 s après le début du
  clip ; réplique à l'écran → depuis 0,15 s avant le début de la phrase dans le clip.
- **Image : jamais modifiée** — seulement mise au format 1080×1920, 30 i/s (Lanczos). Pas
  d'étalonnage, de push-in, de zoom, de ralenti ni de filtre. Les anciens champs `zoom_punch`,
  `vitesse`, `camera` sont ignorés (avertissement dans le rapport).
- **Transitions** : éclair = whip pan de 10 images (flou horizontal, A accélère, B arrive de la
  droite) + whoosh ; flash blanc de 3 images ; à la fin, coupe au pic puis 0,6 s de noir, la carte
  « PARTIE N » pendant 1,2 s et un boom.
- **Sous-titres** : 1-3 mots, Anton, MAJUSCULES, aux 2/3 de la hauteur, mot vert #39FF14,
  alignés au mot par alignement forcé (faster-whisper sur le son Grok, texte du découpage). Le secours
  « énergie » n'est utilisé que si whisper échoue, et le rapport le dit.
- **Son** :
  - réplique à l'écran = le son **entier** du clip du plan, calé sur l'image et prolongé après la
    coupe jusqu'à la fin de la phrase (L-cut) ; sa synchro est fixe, donc un chevauchement avec la
    réplique précédente est signalé ;
  - réplique hors champ = `voix/<id>.wav`, posée comme une voix (J-cut, ≤ 0,25 s entre répliques) ;
  - voix à -16 LUFS ; musique à -18 dB sous les voix et +6 dB sans voix (ducking) ;
  - ambiance des autres clips Grok à **-12 dB sous la musique** (elle suit le ducking) ; flashbacks
    muets ;
  - SFX tirés au hasard ; mix final -14 LUFS, true peak ≤ -1 dBTP.
- **Fichier absent** : carton gris « MANQUANT <id> », listé dans le rapport.
- **Grammaire non respectée** (plan trop long, type répété…) : rien n'est monté, la liste des
  corrections est écrite dans `export/P<n>_grammaire.md` pour le créatif.

## Contrôle (rapport)
Durée 85–95 s · moyenne 2,0–2,5 s et max 3,5 s par plan · pas deux types identiques à la suite ·
≥ 6 inserts, ≥ 4 gros plans de réaction, ≥ 3 éclairs · aucun silence non voulu > 0,6 s ·
-14 LUFS ±1 · chaque voix a ses sous-titres · synchro sans secours · voix Grok ≥ 85 % de mots
reconnus (🔴 sinon, avec les mots en cause) · règle bouche (≤ 1,5 s de voix sur le gros plan du
locuteur) · mouvement dès la 1re seconde · aucun fichier manquant. Chaque écart donne l'id du plan et la correction proposée.

## Choix techniques testés
- **Upscale** : Lanczos. Real-ESRGAN (animevideov3, x4) est plus net mais lisse la peau et prend
  1,7 à 5,1 s par image sur ce processeur (1 à 3 h par partie) : non retenu.
- **Tests** : `python3 montage/tests/fabrique_inbox.py` puis `range_episode.py _test-grok P2` et
  `monte_episode.py _test-grok P2` (vrais clips Grok, noms aléatoires, clip voix hors champ, versions) ;
  `python3 montage/tests/fabrique_test.py` puis `monte_episode.py _test-montage P1`
  (5 clips factices) ; `series/_test-reel/` = synchro sur une vraie voix.
