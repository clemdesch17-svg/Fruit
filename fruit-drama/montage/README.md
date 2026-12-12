# Chaîne de montage automatique — séries TikTok fruit drama

Une histoire = 4 parties de 85–95 s en 9:16. Le montage reproduit la grammaire « TRAPPED » :
un plan toutes les ~2 s, une caméra toujours en mouvement, 9 types de plans qui tournent,
des inserts, des transitions éclair et des sous-titres karaoké avec un mot vert.

## Le circuit complet

| Étape | Qui | Sortie |
|---|---|---|
| 1. Script | le créatif (autre session Claude) | bible + arc + script de la partie |
| 2. Découpage | le créatif | `series/<histoire>/P<n>/decoupage.json` |
| 3. Prompts | le créatif | prompts Grok Image + Grok Imagine par plan, textes ElevenLabs |
| 4. Génération | toi | `clips/P3-01.mp4 …` (Grok, 3 à 6 s, muets) |
| 5. Voix | toi | `voix/P3-V01.mp3 …` (ElevenLabs v3) |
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
Dépose tout en vrac dans `fruit-drama/inbox/` (ou joins les fichiers au message) : clips Grok,
voix, `decoupage.json`, `P<n>_voix_a_generer.csv`, zips (les dates d'origine y sont gardées).
```bash
python3 montage/range_episode.py <histoire> P<n>                       # range + planche de vérification
python3 montage/range_episode.py <histoire> P<n> --decaler P3-12 --de 1  # un plan n'a pas de clip
python3 montage/range_episode.py <histoire> P<n> --echanger P3-05 P3-06
python3 montage/range_episode.py <histoire> P<n> --version P3-05 v1     # impose la version gardée
python3 montage/range_episode.py <histoire> P<n> --pour P3-05           # clip refait = nouvelle version
python3 montage/range_episode.py <histoire> P<n> --placer "<clip>" P3-09
python3 montage/range_episode.py <histoire> P<n> --voix "<voix>" P3-V07.mp3
python3 montage/voix_elevenlabs.py <histoire> P<n> --estimer | --generer  # option A, eleven_v3
python3 montage/sons_cc0.py                                             # banques vides → Freesound CC0
```
- **Clips** : triés par date, associés dans l'ordre des id aux plans sans clip. Plus de clips que
  de plans → les clips consécutifs à la 1re image presque identique sont des versions
  (`P3-05_v1`, `_v2`) ; la meilleure (mouvement + netteté) devient `P3-05.mp4`.
- **Voix déposées** : transcrites et comparées aux textes du découpage ; ≥ 80 % → renommées.
- **Voix générées** (option A) : une voix fixe par personnage (`bible.json` →
  `personnages.<id>.voix_elevenlabs`, `stabilite` 0 / 0.5 / 1), timestamps ElevenLabs gardés
  pour les sous-titres. Clé via le formulaire sécurisé ou `fruit-drama/.env` (jamais commité).
- Les originaux restent dans `P<n>/bruts/` et `P<n>/voix_brutes/` ; l'état est dans `P<n>/rangement.json`.
- Sons : `assets/CREDITS_sons.csv` liste la source et la licence CC0 de chaque son téléchargé.

## Arborescence
```
fruit-drama/
  series/<histoire>/
    bible.json                 police (Anton), taille_sous_titres (134), couleur_mot_vert, personnages
    casting.png
    P1/ … P4/
      decoupage.json           fourni par le créatif
      clips/   P3-01.mp4 …     vidéos Grok
      voix/    P3-V01.mp3 …    voix ElevenLabs (+ P3-V01.timestamps.json facultatif)
      overlays/ build/          générés (build/ n'est pas versionné)
      export/  P3_final.mp4, P3_rapport.md, P3_planche.jpg
  assets/
    sfx/{whoosh,boom,heartbeat,crowd,impact,notification}/    banque libre de droits
    musique/{tension,epique,triste,victoire}/
    polices/   Anton-Regular.ttf, BebasNeue-Regular.ttf
    modeles/   sous_titres.ass, score.ass, notification.ass, horloge.ass, carte_partie.ass
  montage/     monte_episode.py, controle_episode.py, grammaire.py, alignement.py, commun.py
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
    "type": "ensemble", "camera": "auto", "transition_entree": "coupe",
    "zoom_punch": null, "vitesse": 1.0, "flashback": false, "silence_avant": 0.0,
    "voix": [{"fichier": "voix/P3-V01.mp3", "locuteur": "commentateur",
              "texte": "Le CLASICO des jeunes !", "debut_dans_plan": null, "echo": false}],
    "sfx": [{"categorie": "crowd", "debut_dans_plan": 0.0, "gain_db": -10}],
    "overlay": null
  }]
}
```
| Champ | Valeurs |
|---|---|
| `duree` | **obligatoire**, durée à l'écran : 1,5–3,5 s (4 s pour le dernier plan) |
| `in` / `out` | `null` = choisis par le script ; sinon `in` en secondes dans le clip |
| `type` | `ensemble`, `gros_plan_extreme`, `gros_plan`, `insert`, `plongee_pov`, `face_a_face`, `contre_plongee`, `plan_moyen`, `par_dessus_epaule` — jamais deux fois de suite |
| `camera` | `auto` (push-in si le clip est immobile), `push_in`, `fixe` |
| `transition_entree` | `coupe`, `eclair`, `flash_blanc` (`noir` interdit : réservé à la fin) ; le 1er plan est en `coupe` |
| `zoom_punch` | `null` ou `{"echelle": 1.6, "centre": [0.5, 0.35]}` (recadrage net) |
| `vitesse` | 1.0 ; < 1 = ralenti interpolé |
| `flashback` | `true` = N&B, grain, vignette (le clip est une copie d'une autre partie) |
| `silence_avant` | silence voulu avant la 1re voix du plan (ex. 0.5 avant une révélation) |
| `voix[].texte` | texte **sans balises d'émotion** ; **un seul** mot en MAJUSCULES = le mot vert (« Un-ZÉRO » : seule la partie en majuscules est verte) |
| `voix[].debut_dans_plan` | `null` = automatique (0,15 s après le début du plan, ou J-cut 0,2 s avant) |
| `voix[].echo` | `true` = réverb légère et -6 dB |
| `sfx[]` | `categorie` (tirée au hasard dans `assets/sfx/<categorie>/`) ou `fichier` |
| `overlay` | `null`, `{"modele": "score"|"notification"|"horloge", "texte": "2-2"}` (+ `debut_dans_plan`, `duree`) |
| `musique[].piste` | un dossier (`tension`) → piste au hasard, ou un fichier (`epique/02.mp3`) ; `a: null` = jusqu'à la coupe finale |

Une voix peut être plus longue que son plan : elle déborde sur les suivants (L-cut) et les
sous-titres suivent la voix. Seul un chevauchement entre deux voix est signalé.

## Ce que fait le montage
- **Choix du in/out** : 0,3 s jetées au début et à la fin du clip ; avec voix → in à 0,3 s ;
  sans voix → la portion où ça bouge le plus.
- **Image** : 1080×1920, 30 i/s, Lanczos. Push-in 100→106 % sur les plans immobiles.
- **Transitions** : éclair = whip pan de 10 images (flou horizontal, A accélère, B arrive de la
  droite) + whoosh ; flash blanc de 3 images ; à la fin, coupe au pic puis 0,6 s de noir, la carte
  « PARTIE N » pendant 1,2 s et un boom.
- **Sous-titres** : 1-3 mots, Anton, MAJUSCULES, aux 2/3 de la hauteur, mot vert #39FF14,
  alignés au mot (faster-whisper, ou timestamps ElevenLabs s'ils sont fournis). Le secours
  « énergie » n'est utilisé que si whisper échoue, et le rapport le dit.
- **Son** : voix à -16 LUFS chacune, ≤ 0,25 s entre deux répliques, musique à -18 dB sous les
  voix et +6 dB sans voix (ducking), SFX tirés au hasard ; mix final -14 LUFS, true peak ≤ -1 dBTP.
- **Fichier absent** : carton gris « MANQUANT <id> », listé dans le rapport.
- **Grammaire non respectée** (plan trop long, type répété…) : rien n'est monté, la liste des
  corrections est écrite dans `export/P<n>_grammaire.md` pour le créatif.

## Contrôle (rapport)
Durée 85–95 s · moyenne 2,0–2,5 s et max 3,5 s par plan · pas deux types identiques à la suite ·
≥ 6 inserts, ≥ 4 gros plans de réaction, ≥ 3 éclairs · aucun silence non voulu > 0,6 s ·
-14 LUFS ±1 · chaque voix a ses sous-titres · synchro sans secours · mouvement dès la 1re seconde ·
aucun fichier manquant. Chaque écart donne l'id du plan et la correction proposée.

## Choix techniques testés
- **Upscale** : Lanczos. Real-ESRGAN (animevideov3, x4) est plus net mais lisse la peau et prend
  1,7 à 5,1 s par image sur ce processeur (1 à 3 h par partie) : non retenu.
- **Tests** : `python3 montage/tests/fabrique_inbox.py` puis `range_episode.py _test-range P3` (faux inbox) ;
  `montage/tests/faux_elevenlabs.py` = faux serveur pour tester la génération sans clé ;
  `python3 montage/tests/fabrique_test.py` puis `monte_episode.py _test-montage P1`
  (5 clips factices) ; `series/_test-reel/` = synchro sur une vraie voix.
