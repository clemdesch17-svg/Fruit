# Contrôle — _test-grok P2

Vidéo : `export/P2_final.mp4` · 30.4 s · 13 plans · planche : `export/P2_planche.jpg`

**Résultat : 6 KO** (9 OK)

## Vérifications

| | Contrôle | Mesure |
|---|---|---|
| ❌ | Durée totale | 30.4 s (visée 85–95 s) |
| ❌ | Au moins 6 inserts | 3 |
| ❌ | Au moins 4 gros plans de réaction | 3 (gros_plan + gros_plan_extreme) |
| ❌ | Au moins 3 transitions éclair | 0 |
| ❌ | Voix Grok : au moins 85 % des mots reconnus par whisper | 4/5 voix |
| ❌ | Règle bouche : pas plus de 1.5 s de voix sur le gros plan du locuteur | 2 plan(s) |
| ✅ | Durée moyenne des plans | 2.20 s (visée 2.0–2.5 s), 13 plans |
| ✅ | Durée maximale des plans | max 3.00 s |
| ✅ | Pas deux types identiques à la suite | 0 répétition(s) |
| ✅ | Pas de silence non voulu de plus de 0.6 s | 0 trouvé(s) |
| ✅ | Niveau final | -14.3 LUFS intégré (visé -14.0 ±1), true peak -4.4 dBTP (max -1.0) |
| ✅ | Synchro au mot par alignement whisper (pas de secours) | 5/5 voix |
| ✅ | Chaque voix a ses sous-titres (et inversement) | 5 voix, 28 sous-titres ; synchro : whisper (100% des mots placés) |
| ✅ | Mouvement dès la première seconde | mouvement moyen 3.56 (seuil 0.3) |
| ✅ | Tous les clips et voix présents | 0 manquant(s) |

## Écarts et corrections proposées

- **découpage** — ajouter environ 60 s de plans
- **découpage** — ajouter 3 insert(s)
- **découpage** — ajouter 1 gros plan(s) de réaction
- **découpage** — passer 3 changement(s) de lieu en « eclair »
- **P2-05** — 🔴 P2-V02 : 84 % des mots reconnus, non reconnus : m'arrêterai, vieux (« Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant. ») → mot probablement écorché : régénérer dans Grok
- **P2-02** — gros_plan de celeri : 1.6 s de P2-V01.wav sur sa bouche → couper le plan à ~1,5 s et finir la réplique hors champ (réaction, insert ou plan de dos)
- **P2-08** — gros_plan de celeri : 1.6 s de P2-V03.wav sur sa bouche → couper le plan à ~1,5 s et finir la réplique hors champ (réaction, insert ou plan de dos)

## Voix (son Grok) — mots reconnus par whisper

| Voix | Plan | Source | Mots reconnus | Réplique |
|---|---|---|---|---|
| P2-V01 | P2-02 | son du clip (à l'écran) | 92 % — non reconnus : matchs | Le TALENT gagne des matchs, gamin. Le travail, lui, il gagne des carrières. |
| P2-V02 | P2-05 | son du clip (à l'écran) | <span style="color:red">🔴 **84 %** — à régénérer dans Grok — non reconnus : m'arrêterai, vieux</span> | Je m'arrêterai quand ce vieux CON dira mon nom avec respect. Pas avant. |
| P2-V03 | P2-08 | son du clip (à l'écran) | 100 % | T'es PRÊT, gamin. Six mois que j'attendais de voir ça. |
| P2-V04 | P2-10 | clip voix video (7).mp4 | 100 % | Leur attaquant s'est cassé la jambe. Le club du quartier te veut pour la FINALE. Samedi, quinze heures. |
| P2-V05 | P2-12 | son du clip (à l'écran) | 100 % | Six mois. Plus personne va rire de MOI. Plus jamais. |

## Avertissements

- **P2-10** — la voix précédente déborde : voix/P2-V04.wav démarre 1.69 s après le début du plan
- **P2-12** — la réplique P2-V05 (à l'écran, synchro fixe) chevauche la précédente de 1.71 s → raccourcir les plans d'avant ou couper la réplique précédente plus tôt

## Plans

| Plan | Type | Entrée | Début | Durée | in → out | Caméra | Voix |
|---|---|---|---|---|---|---|---|
| P2-01 | insert | coupe | 0.00 | 2.00 | 3.90 → 5.90 | — | 0 |
| P2-02 | gros_plan | coupe | 2.00 | 1.60 | 0.00 → 1.60 | — | 1 |
| P2-03 | plan_moyen | coupe | 3.60 | 2.40 | 2.40 → 4.80 | — | 0 |
| P2-04 | contre_plongee | coupe | 6.00 | 2.20 | 3.20 → 5.40 | — | 0 |
| P2-05 | face_a_face | coupe | 8.20 | 1.80 | 0.42 → 2.22 | — | 1 |
| P2-06 | insert | coupe | 10.00 | 2.00 | 3.40 → 5.40 | — | 0 |
| P2-07 | ensemble | coupe | 12.00 | 2.40 | 2.10 → 4.50 | — | 0 |
| P2-08 | gros_plan | coupe | 14.40 | 1.60 | 0.00 → 1.60 | — | 1 |
| P2-09 | plongee_pov | coupe | 16.00 | 2.60 | 0.50 → 3.10 | — | 0 |
| P2-10 | insert | coupe | 18.60 | 3.00 | 4.00 → 7.00 | — | 1 |
| P2-11 | plan_moyen | coupe | 21.60 | 3.00 | 2.00 → 5.00 | — | 0 |
| P2-12 | gros_plan_extreme | coupe | 24.60 | 1.60 | 0.00 → 1.60 | — | 1 |
| P2-13 | contre_plongee | coupe | 26.20 | 2.40 | 2.00 → 4.40 | — | 0 |

## Voix

| Voix | Plan | Début | Fin | Synchro |
|---|---|---|---|---|
| build/voix_natives/P2-V01.wav | P2-02 | 2.00 | 7.53 | whisper (100% des mots placés) |
| build/voix_natives/P2-V02.wav | P2-05 | 8.20 | 13.22 | whisper (100% des mots placés) |
| build/voix_natives/P2-V03.wav | P2-08 | 14.40 | 20.14 | whisper (100% des mots placés) |
| voix/P2-V04.wav | P2-10 | 20.29 | 26.31 | whisper (100% des mots placés) |
| build/voix_natives/P2-V05.wav | P2-12 | 24.60 | 30.32 | whisper (100% des mots placés) |
