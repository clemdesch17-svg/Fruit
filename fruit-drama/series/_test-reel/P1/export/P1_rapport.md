# Contrôle — _test-reel P1

Vidéo : `export/P1_final.mp4` · 7.4 s · 2 plans · planche : `export/P1_planche.jpg`

**Résultat : 5 KO** (8 OK)

## Vérifications

| | Contrôle | Mesure |
|---|---|---|
| ❌ | Durée totale | 7.4 s (visée 85–95 s) |
| ❌ | Durée moyenne des plans | 2.80 s (visée 2.0–2.5 s), 2 plans |
| ❌ | Au moins 6 inserts | 0 |
| ❌ | Au moins 4 gros plans de réaction | 2 (gros_plan + gros_plan_extreme) |
| ❌ | Au moins 3 transitions éclair | 0 |
| ✅ | Durée maximale des plans | max 2.80 s |
| ✅ | Pas deux types identiques à la suite | 0 répétition(s) |
| ✅ | Pas de silence non voulu de plus de 0.6 s | 0 trouvé(s) |
| ✅ | Niveau final | -14.2 LUFS intégré (visé -14.0 ±1), true peak -4.3 dBTP (max -1.0) |
| ✅ | Synchro au mot par whisper ou ElevenLabs (pas de secours) | 1/1 voix |
| ✅ | Chaque voix a ses sous-titres (et inversement) | 1 voix, 4 sous-titres ; synchro : whisper (100% des mots reconnus) |
| ✅ | Mouvement dès la première seconde | mouvement moyen 0.90 (seuil 0.3) |
| ✅ | Tous les clips et voix présents | 0 manquant(s) |

## Écarts et corrections proposées

- **découpage** — ajouter environ 83 s de plans
- **découpage** — ajouter 6 insert(s)
- **découpage** — ajouter 2 gros plan(s) de réaction
- **découpage** — passer 3 changement(s) de lieu en « eclair »

## Sons

Montage fait **sans** ces banques (vides) : `assets/sfx/boom`.
Dépose des fichiers dedans et relance le montage pour avoir musique et bruitages.

## Avertissements

- **découpage** — durée moyenne des plans 2.80 s (visée 2.0–2.5 s)
- **P1-01** — la voix voix/P1-V01.wav dépasse la coupe finale de 2.10 s (coupée au noir)

## Plans

| Plan | Type | Entrée | Début | Durée | in → out | Caméra | Voix |
|---|---|---|---|---|---|---|---|
| P1-01 | gros_plan | coupe | 0.00 | 2.80 | 0.30 → 3.10 | — | 1 |
| P1-02 | gros_plan_extreme | coupe | 2.80 | 2.80 | 3.10 → 5.90 | — | 0 |

## Voix

| Voix | Plan | Début | Fin | Synchro |
|---|---|---|---|---|
| voix/P1-V01.wav | P1-01 | 0.00 | 7.70 | whisper (100% des mots reconnus) |
