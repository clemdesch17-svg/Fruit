---
name: fd-director
description: Point d'entrée unique pour produire un épisode de série TikTok fruit drama (« fais l'épisode X », « on fait la partie N », « refais la vidéo »). Enchaîne les skills fd-* dans l'ordre avec des portes de qualité bloquantes, de la bible jusqu'à la publication et aux stats. À charger en premier pour toute nouvelle vidéo.
---

# fd-director — l'orchestrateur

## Règles NON NÉGOCIABLES (issues du diagnostic « Le Pressoir » vs IA.VERSE)
1. Épisode de **30 à 45 s** (≤ 60 s seulement pour un épisode final).
2. **Frame 1 = mouvement ou choc**, jamais un plan d'installation.
3. **1 héros + 1 antagoniste** par épisode ; au plus 2 secondaires qui parlent.
4. Enjeu compréhensible en **moins de 2 s** (image + texte d'accroche si besoin).
5. Plans de **1 à 2,5 s** ; aucun plan > 3 s sauf un gros plan émotionnel.
6. Fin = **coupe nette sur le cliffhanger** : pas d'écran noir, pas d'« abonne-toi » plein écran.
7. Chaque épisode se comprend **sans les précédents**.
8. Le héros a un **design fixe** (bloc canonique identique dans chaque prompt).

## Outils réels du projet
- Images : **Grok Image** (9:16, à partir des références de la bible). Vidéo : **Grok Imagine** (clips 6 ou 10 s, une image de départ, dialogue français natif). L'utilisateur génère, Claude écrit les prompts et vérifie chaque clip.
- Ici : ffmpeg, faster-whisper (`pipeline/transcrire.py`), police Anton (`assets/fonts/`), pipeline `pipeline/` (montage.py, fruitpipe.py).

## Pipeline (s'arrêter à chaque porte ✋)
1. `fd-series-bible` — charger/créer univers + fiches persos (blocs canoniques, voix verrouillées).
2. `fd-story` — arc de la série puis script de l'épisode (5 blocs, 3 hooks + 3 cliffhangers notés).
3. `fd-hook` ✋ — le hook doit cocher ≥ 3 critères sur 5.
4. `fd-shots` — liste des plans + prompts Grok (partition minutée, règles anti-bug).
5. `fd-voice` — répliques courtes, voix verrouillées, direction « humaine ».
6. Production : l'utilisateur génère ; Claude vérifie CHAQUE clip (planche de frames + transcription whisper + durée) avant de le valider.
7. `fd-edit` — montage ffmpeg depuis `shots.json` (`scripts/edit.py`).
8. `fd-captions` — sous-titres Anton MAJUSCULES 1-3 mots (intégrés au montage).
9. `fd-qa` ✋ BLOQUANT — `scripts/qa.py` + lecture des planches + checklist humaine. Échec → retour à l'étape fautive + ligne dans `tasks/lessons.md`.
10. `fd-publish` — `publish.md` (légende, hashtags, horaire, couverture).
11. `fd-learn` — stats 24 h / 72 h → `stats/episodes.csv` → leçons + mise à jour des skills.

## Fichiers d'un épisode
`series/<serie>/episodes/S01E0N/` : `script.md`, `shots.json`, `prompts/`, `assets/` (clips validés), `voice/`, `edit/`, `final.mp4`, `qa_report.md`, `publish.md`.
Les clips déjà tournés restent dans `series/<serie>/rendus/partie-N/` ; `shots.json` peut pointer dessus.

## Façon de travailler
- Plan dans `tasks/todo.md` d'abord, cocher au fur et à mesure, preuve à chaque coche (planche, ffprobe, QA).
- Une seule question en amont si blocage réel, puis plus d'interruption.
- Un plan moche ou incohérent est régénéré, jamais gardé « faute de mieux ».
