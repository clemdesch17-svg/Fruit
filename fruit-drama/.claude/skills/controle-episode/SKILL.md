---
name: controle-episode
description: Contrôler une partie de fruit drama montée par montage-episode — lire export/P<n>_rapport.md, regarder la planche, et dire précisément quoi refaire (plan, clip, voix, découpage) avec l'id du plan. À utiliser après chaque montage automatique, ou quand l'utilisateur demande « contrôle P3 », « qu'est-ce qui ne va pas », « quoi refaire ».
---

# controle-episode — lire le rapport et dire quoi refaire

```bash
cd fruit-drama && python3 montage/controle_episode.py <histoire> P<n>   # relancer le contrôle seul
```
Sorties : `series/<histoire>/P<n>/export/P<n>_rapport.md` et `P<n>_planche.jpg` (1 image / 1,5 s).

## Ce que vérifie le rapport
| Contrôle | Seuil |
|---|---|
| Durée totale | 85–95 s |
| Durée moyenne / max des plans | 2,0–2,5 s / 3,5 s (4 s pour le dernier) |
| Types consécutifs | jamais deux fois le même |
| Inserts / gros plans de réaction / éclairs | ≥ 6 / ≥ 4 (gros_plan + gros_plan_extreme) / ≥ 3 |
| Silences non voulus | aucun > 0,6 s (hors noir final et `silence_avant`) |
| Niveau | -14 LUFS ±1, true peak ≤ -1 dBTP |
| Sous-titres | chaque voix a les siens, chacun a sa voix |
| Synchro | alignement whisper ; le secours « énergie » / « APPROX » est un KO à vérifier |
| Voix Grok | ≥ 85 % des mots reconnus par whisper ; 🔴 sinon (mot écorché → régénérer dans Grok) |
| Règle bouche | ≤ 1,5 s de voix sur un gros plan / gros plan extrême du locuteur |
| Ouverture | mouvement dès la première seconde |
| Fichiers | aucun MANQUANT |

## Méthode
1. Lire le rapport en entier, puis **regarder la planche** (Read) : visages déformés, plans
   noirs, sous-titres qui débordent, overlays mal placés — le rapport ne voit pas tout.
2. Classer chaque écart par **responsable**, toujours avec l'id du plan :
   - **Découpage (créatif)** : durée totale, plans trop longs, types répétés, manque d'inserts,
     de réactions ou d'éclairs, silences dus à un plan plus long que sa voix.
   - **Génération (utilisateur)** : clip MANQUANT, clip trop court (dernière image figée),
     visage déformé → « Plan N refait » avec le prompt à corriger.
   - **Voix (utilisateur)** : voix MANQUANTE, synchro de secours (texte ≠ voix, mot mal dit).
   - **Montage (moi)** : niveau, sous-titres, overlays → corriger le script, relancer, et
     noter la leçon dans `tasks/lessons.md`.
3. Répondre en 5-10 lignes : OK/KO global, puis la liste « à refaire » par responsable.
   Ne jamais modifier l'histoire ni forcer un montage sans accord.
