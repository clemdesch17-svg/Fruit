# Chaîne de montage — séries TikTok fruit drama (version simple)

Des vidéos simples, comme les premières parties, avec plus de plans et plus de fluidité.
Une partie = 85–95 s en 9:16, 35–45 plans.

## Le circuit
| Étape | Qui | Sortie |
|---|---|---|
| Série | `/serie <idée>` | `bible.json`, `casting.png`, `da.json` (DA = prompts seulement) |
| Découpage + prompts | `/ecris <histoire> P<n>` ou `/refais` | `P<n>/decoupage.json` (vérifié par `verifie_decoupage.py`) + `P<n>/prompts.md` numéroté |
| Génération | toi, dans Grok, un clip après l'autre dans l'ordre de `prompts.md` | clips (voix comprises) |
| Rangement | `/range <histoire> P<n>` | clips rangés dans l'ordre + planche de vérification |
| Montage | `/monte <histoire> P<n>` | `export/P<n>_final.mp4` + `export/P<n>_rapport.md` |

```bash
cd fruit-drama
python3 montage/verifie_decoupage.py <histoire> P<n>   # découpage, avant de générer
python3 montage/range_episode.py <histoire> P<n>       # rangement
python3 montage/monte_episode.py <histoire> P<n>       # montage puis contrôle
python3 montage/controle_episode.py <histoire> P<n>    # contrôle seul
```

## Ce que fait le montage (et rien d'autre)
1. **Les clips dans l'ordre**, chacun coupé à sa `duree` : depuis 0,3 s après le début du clip ;
   un plan à réplique démarre 0,15 s avant la phrase. L'image n'est **jamais modifiée** :
   seulement mise au format 1080×1920, 30 i/s.
2. **Le son des clips Grok tel quel** (voix + ambiance), un gain par clip pour les égaliser.
   Une réplique plus longue que son plan continue sur le plan suivant (L-cut), dont le son est
   baissé de 14 dB pendant ce temps. Les répliques hors champ (clips voix) sont posées par-dessus.
3. **Musique de fond** basse (-12 dB sous les voix), qui baisse encore quand on parle (-20 dB).
   Pistes : `musique` du découpage, sinon le premier dossier non vide de `assets/musique/`.
4. **Sous-titres karaoké** : 1 à 3 mots, Anton 134, blanc à contour noir, aux 2/3 de la hauteur,
   le mot écrit en MAJUSCULES dans `texte` en vert #39FF14. Calés au mot par alignement
   faster-whisper sur le son Grok.
5. **Transition éclair uniquement quand le lieu change** (champ `decor` différent du plan
   d'avant), avec un whoosh. Coupes sèches partout ailleurs.
6. **Fin** : 0,3 s de noir, la carte « PARTIE N » centrée pendant 1,4 s, un boom.

Rien d'autre : pas d'étalonnage, de filtre, de push-in, de zoom, de ralenti, de grain, de vignette,
d'autres bruitages. Seule exception : un plan `"flashback": true` passe en noir et blanc, son coupé.
Clip absent → carton gris « MANQUANT <id> ».

## Contrôle (rapport court)
`export/P<n>_rapport.md` : durée totale, plans manquants, voix mal reconnues (🔴 sous 85 % de mots
reconnus par whisper, avec les mots en cause → régénérer le clip dans Grok), plus les alertes du
montage (réplique qui en chevauche une autre, réplique coupée par la fin, clip trop court).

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

## Format `decoupage.json`
```json
{
  "histoire": "joue-comme-une-patate", "partie": 3, "titre_carte": "PARTIE 3",
  "musique": [{"de": 0.0, "a": 40.0, "piste": "tension"}, {"de": 40.0, "a": null, "piste": "epique"}],
  "plans": [{
    "id": "P3-01", "clip": "clips/P3-01.mp4", "duree": 2.4, "type": "ensemble", "decor": "terrain",
    "personnages": ["pato"], "description": "ce qu'on voit",
    "voix": [{"fichier": "voix/P3-V01.wav", "locuteur": "commentateur", "hors_champ": true,
              "texte": "Le CLASICO des jeunes !"}]
  }]
}
```
| Champ | Valeurs |
|---|---|
| `clip` | `clips/<id>.mp4` : 1 plan = 1 clip, généré dans l'ordre de `prompts.md` |
| `duree` | **obligatoire** : 1,5–3,5 s (4 s pour le dernier plan) |
| `decor` | le lieu ; un changement de lieu = éclair |
| `type` | `ensemble`, `gros_plan_extreme`, `gros_plan`, `insert`, `plongee_pov`, `face_a_face`, `contre_plongee`, `plan_moyen`, `par_dessus_epaule` |
| `in` | optionnel : seconde de départ dans le clip (sinon automatique) |
| `flashback` | `true` = noir et blanc, son du clip coupé |
| `silence_avant` | silence avant une réplique hors champ (ex. 0.5 avant une révélation) |
| `voix[].texte` | la réplique exacte, **un seul** mot en MAJUSCULES = le mot vert |
| `voix[].fichier` | `voix/<id>.wav` : l'id de la réplique (`P3-V07`) est le nom sans extension |
| `voix[].hors_champ` | `true` = dite par quelqu'un qu'on ne voit pas → « clip voix » Grok |
| `musique[].piste` | un dossier de `assets/musique/` (piste au hasard) ou un fichier |

## Arborescence
```
fruit-drama/
  series/<histoire>/
    bible.json  casting.png  da.json (prompts seulement)
    P1/ … P4/
      decoupage.json  prompts.md
      clips/ P3-01.mp4 …     voix.json  voix/ P3-V07.wav …
      bruts/ voix_brutes/ rangement.json      (originaux et état de /range)
      build/                                  (fichiers de travail, non versionnés)
      export/ P3_final.mp4  P3_rapport.md  P3_verif_clips.jpg
  assets/  sfx/whoosh  sfx/boom  musique/<genre>/  polices/  modeles/
  montage/ monte_episode.py  controle_episode.py  range_episode.py  verifie_decoupage.py
           alignement.py  commun.py  da.py  sons_cc0.py  tests/
```

## Tests
`python3 montage/tests/fabrique_inbox.py` (ou `--desordre`) puis `range_episode.py _test-grok P2`
et `monte_episode.py _test-grok P2` : vrais clips Grok, noms aléatoires, clip voix, versions,
3 changements de lieu.
