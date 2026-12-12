# Contrôle — _test-grok P2

Vidéo : `export/P2_final.mp4` · 21.6 s · 8 plans · planche : `export/P2_planche.jpg`

**Résultat : 5 KO** (10 OK)

## Vérifications

| | Contrôle | Mesure |
|---|---|---|
| ❌ | Durée totale | 21.6 s (visée 85–95 s) |
| ❌ | Au moins 6 inserts | 1 |
| ❌ | Au moins 4 gros plans de réaction | 3 (gros_plan + gros_plan_extreme) |
| ❌ | Au moins 3 transitions éclair (DA) | 0 |
| ❌ | Règle bouche : pas plus de 1.5 s de voix sur le gros plan du locuteur | 2 plan(s) |
| ✅ | Durée moyenne des plans (rythme de la DA) | 2.48 s (visée 2.0–2.5 s, DA « par défaut »), 8 plans |
| ✅ | Durée maximale des plans | max 3.40 s |
| ✅ | Pas deux types identiques à la suite | 0 répétition(s) |
| ✅ | Pas de silence non voulu de plus de 0.6 s | 0 trouvé(s) |
| ✅ | Niveau final | -14.2 LUFS intégré (visé -14.0 ±1), true peak -4.3 dBTP (max -1.0) |
| ✅ | Synchro au mot par alignement whisper (pas de secours) | 5/5 voix |
| ✅ | Voix Grok : au moins 85 % des mots reconnus par whisper | 5/5 voix |
| ✅ | Chaque voix a ses sous-titres (et inversement) | 5 voix, 22 sous-titres ; synchro : whisper (100% des mots placés) |
| ✅ | Mouvement dès la première seconde | mouvement moyen 2.49 (seuil 0.3) |
| ✅ | Tous les clips et voix présents | 0 manquant(s) |

## Écarts et corrections proposées

- **découpage** — ajouter environ 68 s de plans
- **découpage** — ajouter 5 insert(s)
- **découpage** — ajouter 1 gros plan(s) de réaction
- **découpage** — passer 3 changement(s) de lieu en « eclair »
- **P2-02** — gros_plan de celeri : 1.6 s de P2-V01.wav sur sa bouche → couper le plan à ~1,5 s et finir la réplique hors champ (réaction, insert ou plan de dos)
- **P2-06** — gros_plan de celeri : 1.6 s de P2-V03.wav sur sa bouche → couper le plan à ~1,5 s et finir la réplique hors champ (réaction, insert ou plan de dos)

## Voix (son Grok) — mots reconnus par whisper

| Voix | Plan | Source | Mots reconnus | Réplique |
|---|---|---|---|---|
| P2-V01 | P2-02 | son du clip (à l'écran) | 92 % — non reconnus : matchs | Le TALENT gagne des matchs, gamin. Le travail, lui, il gagne des carrières. |
| P2-V02 | P2-04 | son du clip (à l'écran) | 92 % — non reconnus : vieux | Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant. |
| P2-V03 | P2-06 | son du clip (à l'écran) | 100 % | T'es PRÊT, gamin. Six mois que j'attendais de voir ça. |
| P2-V04 | P2-07 | clip voix video (7).mp4 | 100 % | Leur attaquant s'est cassé la jambe. Le club du quartier te veut pour la FINALE. Samedi, quinze heures. |
| P2-V05 | P2-08 | son du clip (à l'écran) | 100 % | Six mois. Plus personne va rire de MOI. Plus jamais. |

## Avertissements

- **P2-04** — la réplique P2-V02 (à l'écran, synchro fixe) chevauche la précédente de 0.33 s → raccourcir les plans d'avant ou couper la réplique précédente plus tôt
- **P2-06** — la réplique P2-V03 (à l'écran, synchro fixe) chevauche la précédente de 0.08 s → raccourcir les plans d'avant ou couper la réplique précédente plus tôt
- **P2-07** — la voix précédente déborde : voix/P2-V04.wav démarre 4.29 s après le début du plan
- **P2-07** — la voix voix/P2-V04.wav dépasse la coupe finale de 3.91 s (coupée au noir)
- **P2-08** — la réplique P2-V05 (à l'écran, synchro fixe) chevauche la précédente de 6.91 s → raccourcir les plans d'avant ou couper la réplique précédente plus tôt

## Plans

| Plan | Type | Entrée | Début | Durée | in → out | Note | Voix |
|---|---|---|---|---|---|---|---|
| P2-01 | insert | coupe | 0.00 | 2.00 | 0.30 → 2.30 | — | 0 |
| P2-02 | gros_plan | coupe | 2.00 | 1.60 | 0.00 → 1.60 | — | 1 |
| P2-03 | contre_plongee | coupe | 3.60 | 3.20 | 0.30 → 3.50 | — | 0 |
| P2-04 | face_a_face | coupe | 6.80 | 1.80 | 0.27 → 2.07 | — | 1 |
| P2-05 | ensemble | coupe | 8.60 | 3.20 | 0.30 → 3.50 | — | 0 |
| P2-06 | gros_plan | coupe | 11.80 | 1.60 | 0.00 → 1.60 | — | 1 |
| P2-07 | plan_moyen | coupe | 13.40 | 3.40 | 0.30 → 3.70 | — | 1 |
| P2-08 | gros_plan_extreme | coupe | 16.80 | 3.00 | 0.00 → 3.00 | — | 1 |

## Voix

| Voix | Plan | Début | Fin | Synchro |
|---|---|---|---|---|
| build/voix_natives/P2-V01.wav | P2-02 | 2.00 | 7.53 | whisper (100% des mots placés) |
| build/voix_natives/P2-V02.wav | P2-04 | 6.80 | 12.13 | whisper (100% des mots placés) |
| build/voix_natives/P2-V03.wav | P2-06 | 11.80 | 17.54 | whisper (100% des mots placés) |
| voix/P2-V04.wav | P2-07 | 17.69 | 23.71 | whisper (100% des mots placés) |
| build/voix_natives/P2-V05.wav | P2-08 | 16.80 | 22.52 | whisper (100% des mots placés) |
