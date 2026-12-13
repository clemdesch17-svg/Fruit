---
name: sous-titres-tiktok
description: Sous-titres des épisodes TikTok fruit drama montés avec tools/ — mot par mot sur les timestamps réels (faster-whisper, texte corrigé par script.md), 1-2 mots, MAJUSCULES, Anton blanc gras contour noir, mots-clés en jaune, tiers inférieur hors zones UI TikTok, carton « PARTIE 2 ? » sur la dernière réplique. Script tools/subs.py. À utiliser pour régler ou corriger les sous-titres.
---

# sous-titres-tiktok

## Style (fixe)
- **1-2 mots à la fois**, MAJUSCULES, police **Anton** (`assets/fonts/Anton-Regular.ttf`), blanc, gras, contour noir 7 px, ombre légère, ponctuation finale retirée (sauf ? et !).
- **Mots-clés en jaune** (#FFE500 par défaut, serie.json `"couleur_mots_cles"`) : insultes, noms, émotions. Sources : mots en MAJUSCULES dans `script.md`, serie.json `"mots_cles"` et `"persos"`, lexique de subs.py. `"pas_mots_cles"` pour en retirer.
- **Position** : centrés dans le tiers inférieur, ligne de base y = 1480 (serie.json `"subs_y"`), marges 130 px : jamais dans le bas 20 % (≥ 1536) ni dans la colonne droite 12 % (boutons TikTok). Visages au-dessus de y ≈ 1450.
- **Timestamps réels** des mots (whisper `word_timestamps=True`, recalés sur l'énergie du son), jamais estimés. Un sous-titre reste jusqu'au suivant (max +0,35 s après le mot).
- **Fin** : « PARTIE 2 ? » jaune, 1,6 s avant la fin, juste au-dessus des sous-titres, PENDANT la dernière réplique (serie.json/épisode `"fin_texte"`, `"fin_duree"`).

## Texte juste
- Avec `script.md` (format dans tools/script.py) : analyse.py aligne la transcription sur le script → on garde les TEMPS de whisper et le TEXTE du script (« Mabel » → « ma belle »). Ce que Grok improvise hors script reste tel qu'entendu.
- Sinon, corriger à la main `work/edl.json` → `audio[].mots[].mot`, puis `python3 tools/run.py episodes/<ep> --depuis subs`.
- Whisper invente « Sous-titres réalisés par… » sur les passages muets : filtré automatiquement.

## Vérifier
Planche `out/planche.jpg` + une image plein format sur 2-3 sous-titres (pas sur un visage, pas coupé à droite, mot-clé bien jaune).
