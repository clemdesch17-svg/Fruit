# Contrôle — _test-montage P1

Vidéo : `export/P1_final.mp4` · 14.3 s · 5 plans · planche : `export/P1_planche.jpg`

**Résultat : 7 KO** (8 OK)

## Vérifications

| | Contrôle | Mesure |
|---|---|---|
| ❌ | Durée totale | 14.3 s (visée 85–95 s) |
| ❌ | Au moins 6 inserts | 1 |
| ❌ | Au moins 4 gros plans de réaction | 1 (gros_plan + gros_plan_extreme) |
| ❌ | Au moins 3 transitions éclair | 2 |
| ❌ | Synchro au mot par alignement whisper (pas de secours) | 0/5 voix |
| ❌ | Voix Grok : au moins 85 % des mots reconnus par whisper | 0/5 voix |
| ❌ | Règle bouche : pas plus de 1.5 s de voix sur le gros plan du locuteur | 1 plan(s) |
| ✅ | Durée moyenne des plans | 2.50 s (visée 2.0–2.5 s), 5 plans |
| ✅ | Durée maximale des plans | max 3.00 s |
| ✅ | Pas deux types identiques à la suite | 0 répétition(s) |
| ✅ | Pas de silence non voulu de plus de 0.6 s | 0 trouvé(s) |
| ✅ | Niveau final | -14.1 LUFS intégré (visé -14.0 ±1), true peak -4.6 dBTP (max -1.0) |
| ✅ | Chaque voix a ses sous-titres (et inversement) | 5 voix, 10 sous-titres ; synchro : energie (1 segment par mot) |
| ✅ | Mouvement dès la première seconde | mouvement moyen 0.90 (seuil 0.3) |
| ✅ | Tous les clips et voix présents | 0 manquant(s) |

## Écarts et corrections proposées

- **découpage** — ajouter environ 76 s de plans
- **découpage** — ajouter 5 insert(s)
- **découpage** — ajouter 3 gros plan(s) de réaction
- **découpage** — passer 1 changement(s) de lieu en « eclair »
- **P1-01** — P1-V01 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, ou régénérer la réplique dans Grok
- **P1-02** — P1-V02 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, ou régénérer la réplique dans Grok
- **P1-03** — P1-V03 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, ou régénérer la réplique dans Grok
- **P1-04** — P1-V04 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, ou régénérer la réplique dans Grok
- **P1-05** — P1-V05 synchronisée par « energie (1 segment par mot) » (whisper n'a pas reconnu assez de mots) → vérifier que le texte correspond au son, ou régénérer la réplique dans Grok
- **P1-01** — 🔴 P1-V01 : 0 % des mots reconnus, non reconnus : Le, CLASICO, des, jeunes (« Le CLASICO des jeunes ! ») → mot probablement écorché : régénérer dans Grok
- **P1-02** — 🔴 P1-V02 : 0 % des mots reconnus, non reconnus : Ce, soir, c'est, mon, MATCH (« Ce soir, c'est mon MATCH. ») → mot probablement écorché : régénérer dans Grok
- **P1-03** — 🔴 P1-V03 : 0 % des mots reconnus, non reconnus : Golden, chambre, le, banc, du, POTAGER (« Golden chambre le banc du POTAGER ! ») → mot probablement écorché : régénérer dans Grok
- **P1-04** — 🔴 P1-V04 : 0 % des mots reconnus, non reconnus : T'as, aucun, TALENT (« T'as aucun TALENT… ») → mot probablement écorché : régénérer dans Grok
- **P1-05** — 🔴 P1-V05 : 0 % des mots reconnus, non reconnus : Toi, tu, vas, PAYER (« Toi… tu vas PAYER. ») → mot probablement écorché : régénérer dans Grok
- **P1-02** — gros_plan_extreme de golden : 2.0 s de P1-V02.mp3 sur sa bouche → couper le plan à ~1,5 s et finir la réplique hors champ (réaction, insert ou plan de dos)

## Voix (son Grok) — mots reconnus par whisper

| Voix | Plan | Source | Mots reconnus | Réplique |
|---|---|---|---|---|
| P1-V01 | P1-01 | fichier du découpage | <span style="color:red">🔴 **0 %** — à régénérer dans Grok — non reconnus : Le, CLASICO, des, jeunes</span> | Le CLASICO des jeunes ! |
| P1-V02 | P1-02 | fichier du découpage | <span style="color:red">🔴 **0 %** — à régénérer dans Grok — non reconnus : Ce, soir, c'est, mon, MATCH</span> | Ce soir, c'est mon MATCH. |
| P1-V03 | P1-03 | fichier du découpage | <span style="color:red">🔴 **0 %** — à régénérer dans Grok — non reconnus : Golden, chambre, le, banc, du, POTAGER</span> | Golden chambre le banc du POTAGER ! |
| P1-V04 | P1-04 | fichier du découpage | <span style="color:red">🔴 **0 %** — à régénérer dans Grok — non reconnus : T'as, aucun, TALENT</span> | T'as aucun TALENT… |
| P1-V05 | P1-05 | fichier du découpage | <span style="color:red">🔴 **0 %** — à régénérer dans Grok — non reconnus : Toi, tu, vas, PAYER</span> | Toi… tu vas PAYER. |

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
