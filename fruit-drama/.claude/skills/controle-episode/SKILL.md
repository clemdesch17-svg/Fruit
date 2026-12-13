---
name: controle-episode
description: Contrôle court d'une partie de fruit drama montée — durée totale, plans manquants, voix mal reconnues (à régénérer dans Grok), alertes du montage. « contrôle P3 », « qu'est-ce qui ne va pas », « quoi refaire ».
---

# controle-episode — le rapport court

```bash
cd fruit-drama && python3 montage/controle_episode.py <histoire> P<n>
```
Sortie : `series/<histoire>/P<n>/export/P<n>_rapport.md`, avec seulement :
- la durée totale ;
- les plans manquants ;
- les voix mal reconnues (🔴 sous 85 % de mots reconnus par whisper, avec les mots en cause) ;
- les alertes du montage (réplique qui en chevauche une autre, réplique coupée par la fin,
  clip trop court).

Répondre en quelques lignes, avec l'id de chaque plan ou voix à refaire. Ne rien ajouter d'autre.
