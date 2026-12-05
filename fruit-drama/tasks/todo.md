# TODO — Fruit Drama TikTok

- [x] Installer les 3 skills + PROMPT-SHOWRUNNER.md (preuve : arborescence listée)
- [ ] Lancer tiktok-trend-scout → brief tendances + stack du mois
- [ ] Choisir l'outil vidéo principal (Veo 3 ou Kling) et prendre l'abonnement
- [ ] Lancer fruit-drama-showrunner → choisir 1 concept → bible + 4 parties
- [ ] Générer les fiches personnages (Nano Banana / Midjourney) et les valider
- [ ] Lancer fruit-drama-production-pack sur la Partie 1
- [ ] Produire P1 (keyframes → vidéos → voix → montage CapCut)
- [ ] Kit de publication + calendrier (tiktok-trend-scout étape 3)
- [ ] Publier P1 avec étiquette « contenu IA » ; P2-P4 à J+1, J+2, J+3
- [ ] Bilan stats après P4 (tiktok-trend-scout étape 4) → lessons.md

## LE PRESSOIR — Partie 2 (refonte « plus naturel, plus intéressant ») — 2026-12-05
- [x] P1 montée (1:32) + description ; couverture P1 = prompt Grok Image donné
- [x] Valider le nouveau découpage P2 (13 plans au lieu de 17, ~1:28)
- [x] Skills voix (jeu-et-voix) et mise en scène (cinematographie) refaits + voix verrouillées dans la bible
- [x] Réécrire partie-2.md, prod-partie-2.md, grok-partie-2.md
- [ ] 2 nouvelles images de référence : G_pitaya_grenad_coco-porte (porte déjà visible), S_figo-porte (Figo tient la porte)
- [ ] Production plan par plan (vérif planche + transcription) → montage → description

## MISSION « Fruit Drama Viral » — système de skills fd-* (2026-12-05)
Règles non négociables : épisode 30-45 s, frame 1 = mouvement, 1 héros + 1 antagoniste, enjeu < 2 s, plans 1-2,5 s, coupe nette sans écran de fin, compréhensible seul, design héros fixe.
Outils réels : Grok Imagine (vidéo) + Grok Image (images) ; ffmpeg + faster-whisper ici ; police Anton (assets/fonts).
- [ ] 1. Créer les 11 skills dans .claude/skills/ : fd-director, fd-series-bible, fd-story, fd-hook, fd-shots, fd-voice, fd-edit, fd-captions, fd-qa, fd-publish, fd-learn (reprendre les règles Grok déjà validées des anciens skills, les anciens doublons renvoient vers fd-*)
- [ ] 2. Scripts : fd-edit/scripts/edit.py (montage depuis shots.json, réutilise pipeline/montage.py), fd-captions (sous-titres Anton MAJ 1-3 mots, mot-clé jaune, pop, zone sûre), fd-qa/scripts/qa.py (durée, planches, coupes, ouverture, fin, audio → qa_report.md)
- [ ] 3. Test : nouvelle P1 du Pressoir 35-45 s à partir des clips existants → series/le-pressoir/episodes/S01E01/{script.md, shots.json, final.mp4, qa_report.md, publish.md}
- [ ] 4. QA passée avec preuves (ffprobe, planches regardées) + résumé des changements
- [ ] 5. Appliquer les nouvelles règles à la P2 en cours (resserrer à 30-45 s)
