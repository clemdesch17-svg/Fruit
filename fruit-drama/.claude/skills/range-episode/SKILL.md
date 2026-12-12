---
name: range-episode
description: Ranger automatiquement tout ce que l'utilisateur dépose en vrac (clips Grok aux noms aléatoires, voix ElevenLabs, decoupage.json, CSV des voix, zips, banques de sons) dans series/<histoire>/P<n>/ — « /range <histoire> P<n> », « range P3 », « j'ai déposé les clips », « décale à partir de P3-12 », « échange P3-05 et P3-06 », « garde la v1 de P3-05 », « génère les voix ». Associe les clips aux plans par date, détecte les versions, identifie les voix par transcription, génère les voix ElevenLabs v3 (option A), montre une planche de vérification, puis enchaîne sur /monte.
---

# range-episode — « /range <histoire> P<n> »

Scripts dans `fruit-drama/montage/` : `range_episode.py`, `voix_elevenlabs.py`, `sons_cc0.py`.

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
`"plans"` en `decoupage.json` (l'ancien est gardé en copie), le CSV en `P<n>_voix_a_generer.csv`,
les sons d'un zip rangé par dossiers (`whoosh/`, `tension/`…) dans les banques, les clips dans
`bruts/` (noms d'origine), les voix dans `voix_brutes/`, puis :
- **clips** : triés par date, associés aux plans **sans clip** dans l'ordre des id. S'il y a plus
  de clips que de plans libres, les clips consécutifs dont la 1re image se ressemble le plus
  (même image de départ Grok) deviennent `P3-05_v1`, `P3-05_v2` ; la meilleure (mouvement +
  netteté) devient `P3-05.mp4`, et le rapport dit laquelle et pourquoi ;
- **voix (option B)** : transcrites (faster-whisper) et comparées aux textes du découpage ;
  ≥ 80 % → renommées `P<n>-Vxx.mp3` ; sinon « à confirmer » → **demander à l'utilisateur**.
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
| « cette voix c'est P3-V07 » | `--voix "<nom brut>" P3-V07.mp3` |
Après chaque ajustement : renvoyer la planche.

## 3. Voix — option A (préférée) : génération ElevenLabs v3
1. `python3 montage/voix_elevenlabs.py <histoire> P<n> --estimer` → donner le **nombre de
   caractères** à l'utilisateur et attendre son accord avant de générer.
2. Voix fixe par personnage dans `series/<histoire>/bible.json` :
   `"personnages": {"pato": {"voix_elevenlabs": "<voice_id>", "stabilite": 0.5}}` (v3 : 0 / 0.5 / 1).
   `--voix-dispo` liste les voix du compte pour choisir.
3. Clé : demandée **une seule fois** via le formulaire sécurisé (outil `request_credential`,
   hôte `api.elevenlabs.io`, en-tête `xi-api-key`) — jamais collée dans le chat. Alternative
   locale : `fruit-drama/.env` avec `ELEVENLABS_API_KEY=…` (ignoré par git).
4. `--generer` : crée `voix/P<n>-Vxx.mp3` + `.timestamps.json` (sous-titres calés au caractère).

## 4. Sons
Si une banque de `assets/sfx` ou `assets/musique` est vide : `python3 montage/sons_cc0.py`
(Freesound, licence CC0 vérifiée, crédits dans `assets/CREDITS_sons.csv`). Code 3 = réseau
bloqué → demander un zip de sons à l'utilisateur.

## 5. Fin
Lister ce qui manque (rapport « Ce qui manque »). Si **complet** → lancer directement
`/monte <histoire> P<n>` (skill montage-episode). Sinon attendre ; si l'utilisateur dit
« monte quand même » → `/monte` (les absents deviennent des cartons MANQUANT).

## Pièges
- L'association par date suppose que l'utilisateur génère et télécharge dans l'ordre du
  découpage : la planche de vérification est **obligatoire** avant de monter.
- Ne jamais supprimer `bruts/` ni `voix_brutes/` : ce sont les originaux.
