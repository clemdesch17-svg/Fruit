# Contrôle — _test-montage P1

Vidéo : `export/P1_final.mp4` · 14.3 s · 5 plans · planche : `export/P1_planche.jpg`

**Résultat : 6 KO** (7 OK)

## Vérifications

| | Contrôle | Mesure |
|---|---|---|
| ❌ | Durée totale | 14.3 s (visée 85–95 s) |
| ❌ | Au moins 6 inserts | 1 |
| ❌ | Au moins 4 gros plans de réaction | 1 (gros_plan + gros_plan_extreme) |
| ❌ | Au moins 3 transitions éclair | 2 |
| ❌ | Pas de silence non voulu de plus de 0.6 s | 1 trouvé(s) |
| ❌ | Synchro au mot par whisper ou ElevenLabs (pas de secours) | 0/5 voix |
| ✅ | Durée moyenne des plans | 2.50 s (visée 2.0–2.5 s), 5 plans |
| ✅ | Durée maximale des plans | max 3.00 s |
| ✅ | Pas deux types identiques à la suite | 0 répétition(s) |
| ✅ | Niveau final | -14.0 LUFS intégré (visé -14.0 ±1), true peak -11.3 dBTP (max -1.0) |
| ✅ | Chaque voix a ses sous-titres (et inversement) | 5 voix, 10 sous-titres ; synchro : energie (1 segment par mot) |
| ✅ | Mouvement dès la première seconde | mouvement moyen 0.90 (seuil 0.3) |
| ✅ | Tous les clips et voix présents | 0 manquant(s) |

## Écarts et corrections proposées

- **découpage** — ajouter environ 76 s de plans
- **découpage** — ajouter 5 insert(s)
- **découpage** — ajouter 3 gros plan(s) de réaction
- **découpage** — passer 1 changement(s) de lieu en « eclair »
- **P1-05** — silence de 1.51 s à 10.99 s → rapprocher la voix suivante, ajouter musique/SFX, ou marquer silence_avant
- **P1-01** — voix/P1-V01.mp3 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond à la voix, ou fournir les timestamps ElevenLabs
- **P1-02** — voix/P1-V02.mp3 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond à la voix, ou fournir les timestamps ElevenLabs
- **P1-03** — voix/P1-V03.mp3 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond à la voix, ou fournir les timestamps ElevenLabs
- **P1-04** — voix/P1-V04.mp3 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond à la voix, ou fournir les timestamps ElevenLabs
- **P1-05** — voix/P1-V05.mp3 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond à la voix, ou fournir les timestamps ElevenLabs

## Sons

Montage fait **sans** ces banques (vides) : `assets/musique/tension`, `assets/sfx/boom`, `assets/sfx/crowd`, `assets/sfx/whoosh`.
Dépose des fichiers dedans et relance le montage pour avoir musique et bruitages.

## Plans

| Plan | Type | Entrée | Début | Durée | in → out | Caméra | Voix |
|---|---|---|---|---|---|---|---|
| P1-01 | ensemble | coupe | 0.00 | 2.50 | 0.30 → 2.80 | — | 1 |
| P1-02 | gros_plan_extreme | eclair | 2.50 | 2.00 | 0.30 → 2.30 | push-in | 1 |
| P1-03 | insert | coupe | 4.50 | 2.60 | 0.30 → 1.60 | — · ×0.5 | 1 |
| P1-04 | face_a_face | eclair | 7.10 | 2.40 | 0.30 → 2.70 | push-in · flashback | 1 |
| P1-05 | contre_plongee | flash_blanc | 9.50 | 3.00 | 0.30 → 3.30 | — | 1 |

## Voix

| Voix | Plan | Début | Fin | Synchro |
|---|---|---|---|---|
| voix/P1-V01.mp3 | P1-01 | 0.15 | 2.03 | energie (1 segment par mot) |
| voix/P1-V02.mp3 | P1-02 | 2.30 | 4.39 | energie (1 segment par mot) |
| voix/P1-V03.mp3 | P1-03 | 4.44 | 7.08 | energie (1 segment par mot) |
| voix/P1-V04.mp3 | P1-04 | 7.25 | 8.79 | energie (1 segment par mot) |
| voix/P1-V05.mp3 | P1-05 | 9.30 | 11.13 | energie (1 segment par mot) |
