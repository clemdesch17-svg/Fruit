---
name: range-episode
description: Ranger automatiquement tout ce que l'utilisateur dépose en vrac (clips Grok de plan et clips voix aux noms aléatoires, decoupage.json, zips, banques de sons) dans series/<histoire>/P<n>/ — « /range <histoire> P<n> », « range P3 », « j'ai déposé les clips », « décale à partir de P3-12 », « échange P3-05 et P3-06 », « garde la v1 de P3-05 ». Range les clips dans l'ordre de génération (= ordre de prompts.md, clips voix compris), vérifie à l'écoute (whisper) que chaque clip contient la réplique prévue, détecte les versions, extrait les voix hors champ, montre une planche de vérification avec le taux de mots reconnus, puis enchaîne sur /monte. Toutes les voix viennent de Grok (pas d'ElevenLabs).
---

# range-episode — « /range <histoire> P<n> »

Scripts dans `fruit-drama/montage/` : `range_episode.py`, `sons_cc0.py`.
**Toutes les voix viennent du son des clips Grok** : répliques à l'écran dans le son du clip du
plan, répliques hors champ dans des « clips voix » Grok dont on ne garde que le son.

## 0. Faire entrer les fichiers dans l'inbox
- Fichiers joints au message (dans `/root/.claude/uploads/…`) : les copier dans `fruit-drama/inbox/`
  **dans l'ordre où ils apparaissent dans le message**, avec `cp -p` (garde la date), en retirant
  le préfixe `xxxxxxxx-` du nom.
- Fichiers poussés par git dans `fruit-drama/inbox/` : la date de fichier est celle du checkout,
  inutilisable → demander un zip (les dates des clips y sont conservées) ou l'ordre.

## 1. Ranger
```bash
cd fruit-drama && python3 montage/range_episode.py <histoire> P<n>
```
Le script : décompresse les zips (dates d'origine gardées), range le `.json` qui contient
`"plans"` en `decoupage.json` (l'ancien est gardé en copie), les sons d'un zip rangé par dossiers
(`whoosh/`, `tension/`…) dans les banques, les clips dans `bruts/` (noms d'origine), les sons
audio isolés dans `voix_brutes/`, puis :
- **ordre de génération** : l'utilisateur génère les clips un par un dans l'ordre de prompts.md
  (chaque plan, puis le clip voix de sa réplique hors champ). Les clips sont triés par date et
  posés dans cet ordre sur les prompts encore sans clip. S'il y a plus de clips que de prompts
  libres, les clips consécutifs dont la 1re image se ressemble le plus deviennent `P3-05_v1`,
  `P3-05_v2` ;
- **vérification à l'écoute** : chaque clip est transcrit (faster-whisper, en cache). Réplique
  prévue reconnue → taux ; réplique d'un autre prompt entendue → « ⚠ ordre de génération
  décalé ? » → proposer `--echanger A B` / `--decaler X --de ±1` / `--placer clip X` (X = plan
  ou clip voix `P3-V07`) ;
- **version gardée** : la réplique la mieux dite d'abord (taux × 3), puis mouvement + netteté ;
  le rapport dit laquelle et pourquoi ;
- **voix.json** : source de chaque réplique (son du clip du plan + début/fin de la phrase, ou
  `voix/<id>.wav` extrait du clip voix, coupé et légèrement débruité) et **taux de mots
  reconnus** ; 🔴 sous 85 % avec les mots en cause = à régénérer dans Grok ;
- sons audio déposés : rattachés à une réplique à partir de 80 %, sinon « à confirmer » →
  **demander à l'utilisateur** ;
- sorties : `export/P<n>_verif_clips.jpg` + `export/P<n>_rangement.md` ; code 0 si complet.

## 2. Montrer la planche et attendre la validation
Lire la planche (Read), l'envoyer (SendUserFile) avec 3-5 lignes : clips associés, versions
choisies, voix identifiées, ce qui manque. Traduire les réponses de l'utilisateur :
| L'utilisateur dit | Commande |
|---|---|
| « décale à partir de P3-12 » (un plan sans clip) | `--decaler P3-12 --de 1` (`--de -1` pour l'autre sens) |
| « échange P3-05 et P3-06 » | `--echanger P3-05 P3-06` |
| « garde la v1 de P3-05 » | `--version P3-05 v1` |
| « P3-05 refait » (nouveau clip déposé) | `--pour P3-05` (le nouveau clip devient une version) |
| « ce clip-là c'est P3-09 » | `--placer "<nom brut>" P3-09` |
| « ce son c'est P3-V07 » | `--voix "<nom brut>" P3-V07` |
| « ce clip-là c'est la voix de P3-V07 » | le redéposer ; s'il n'est pas reconnu, la réplique est écorchée → le régénérer |
Après chaque ajustement : renvoyer la planche.

## 3. Voix à régénérer
Pour chaque 🔴 du rapport (taux < 85 %), dire à l'utilisateur quel clip régénérer dans Grok et
quels mots n'ont pas été reconnus. Une réplique introuvable (MANQUANTE) = clip pas encore
déposé, ou réplique tellement écorchée qu'elle n'est pas reconnue (< 60 %).

## 4. Sons
Si une banque de `assets/sfx` ou `assets/musique` est vide : `python3 montage/sons_cc0.py`
(Freesound, licence CC0 vérifiée, crédits dans `assets/CREDITS_sons.csv`). Code 3 = réseau
bloqué → demander un zip de sons à l'utilisateur.

## 5. Fin
Lister ce qui manque (rapport « Ce qui manque »). Si **complet** → lancer directement
`/monte <histoire> P<n>` (skill montage-episode). Sinon attendre ; si l'utilisateur dit
« monte quand même » → `/monte` (les absents deviennent des cartons MANQUANT).

## Pièges
- Le rangement suppose que l'utilisateur génère et télécharge dans l'ordre de prompts.md : la
  planche de vérification et les alertes « ordre décalé ? » sont **obligatoires** à regarder.
- Ne jamais supprimer `bruts/` ni `voix_brutes/` : ce sont les originaux.
- whisper confond parfois des homophones (« vieux » / « vieil ») : un 🔴 à 80-84 % avec un seul
  mot proche mérite une écoute avant de faire régénérer.
