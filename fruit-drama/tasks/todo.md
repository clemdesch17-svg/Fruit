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
- [x] 1. Créer les 11 skills dans .claude/skills/ : fd-director, fd-series-bible, fd-story, fd-hook, fd-shots, fd-voice, fd-edit, fd-captions, fd-qa, fd-publish, fd-learn (reprendre les règles Grok déjà validées des anciens skills, les anciens doublons renvoient vers fd-*)
- [x] 2. Scripts : fd-edit/scripts/edit.py (montage depuis shots.json, réutilise pipeline/montage.py), fd-captions (sous-titres Anton MAJ 1-3 mots, mot-clé jaune, pop, zone sûre), fd-qa/scripts/qa.py (durée, planches, coupes, ouverture, fin, audio → qa_report.md)
- [x] 3. Test : nouvelle P1 du Pressoir 35-45 s à partir des clips existants → series/le-pressoir/episodes/S01E01/{script.md, shots.json, final.mp4, qa_report.md, publish.md}
- [x] 4. QA passée avec preuves (ffprobe, planches regardées) + résumé des changements
- [ ] ~~5.~~ (remplacé par la V2 ci-dessous) Appliquer les nouvelles règles à la P2 en cours (resserrer à 30-45 s)

## MISSION V2 « Fruit Drama Viral » — épisodes ~1 min, montage depuis rushes/ (2026-12-05)
Règles : 50-75 s (la durée suit l'histoire, zéro seconde morte), relance vers 25-35 s, frame 1 = mouvement/choc, 1 héros + 1 antagoniste (≤ 2 secondaires qui parlent), enjeu < 2 s, plans 1-2,5 s (≤ 3 s sauf gros plan émotion ; > 4 s = échec), coupe nette, compréhensible seul, héros fixe.
Outil réel de l'utilisateur : Grok Imagine / Grok Image (prompts compatibles Veo / Nano Banana).
- [x] 1. Mettre à jour les 11 skills fd-* (durée ~1 min, rushes/, LISTE_PLANS.md + noms P01/P02b, variantes des plans clés, 25-35 plans, hook 3/5 critères, bible/univers.md + bible/persos/, légende NUMÉRO X — PARTIE Y, edit/montage.md)
- [x] 2. (écrits ; qa.py V2 à valider sur la P2) Scripts : fd-edit/scripts/rushes.py (inventaire ffprobe + planches 4 i/s + plans manquants), edit.py (rushes/ → final.mp4 + edit/montage.md, punch-in, texte écran), qa.py (alerte < 40 / > 75 s, temps mort > 1,5 s = échec, relance 25-35 s, 2 dernières s, coupes, ouverture, audio)
- [ ] ~~3.~~ abandonné (P1 déjà en ligne, demande utilisateur) S01E01 : rushes existants copiés dans episodes/S01E01/rushes/, montage ~1 min sans remplissage, QA + planches regardées
- [ ] ~~4.~~ abandonné (P1) prompts/LISTE_PLANS.md : plans manquants à générer (nouveau hook « fruit dans le pressoir » + alternatives, retour du Durian au climax…)
- [ ] ~~5.~~ abandonné (P1) Livrer final.mp4, qa_report.md, publish.md + résumé des changements ; commit + push
- [x] 6. P2 montée (53,2 s, QA passe) au format ~1 min (rushes/ + LISTE_PLANS + rushes.py/edit.py/qa.py V2 testés dessus) (remplace la proposition 30 s)

## [2026-12-13] CHAÎNE DE MONTAGE « FLUIDE » (prompt utilisateur : clips Grok → épisode ~90 s)
Plan :
- [x] Structure : episodes/<serie>_<ep>/{clips,work,out}, assets/{sfx,music,ambiances}, tools/
- [x] tools/probe.py — inventaire + audio 48 kHz extrait (la vidéo n'est encodée qu'une fois, au rendu)
- [x] tools/analyse.py — faster-whisper mot par mot, zones mortes (diff d'images), zoom lent (recherche d'échelle), pic de mouvement → work/analyse.json
- [x] tools/edl.py — règles §2 : cœur du clip, dialogue ±0,15 s, découpe > 4 s (réaction de l'autre en L-cut, sinon punch-in 1,15 max 1/15 s), J/L-cuts alternés, SFX → work/edl.json + out/edl.md (éditable)
- [x] tools/sound.py — timeline voix (numpy), voix égalisées, lit ambiance + musique avec ducking, SFX, loudnorm 2 passes −14 LUFS / TP −1
- [x] tools/subs.py — .ass 1-2 mots MAJ, Anton blanc contour noir, mots-clés jaunes, zones sûres
- [x] tools/render.py — un seul encodage H.264 veryfast crf 18 + AAC 192k
- [x] tools/qa.py — cibles §4 + planche contact + clips à regénérer → out/rapport.md (code retour ≠ 0 si échec)
- [x] tools/shotlist.py — script.md → liste de clips Grok 3-6 s + prompts anti-temps-mort
- [x] 5 skills : montage-fluide, son-tiktok, sous-titres-tiktok, qa-montage, shotlist-grok
- [x] Test à blanc sur les rushes « Le coco » P3 (17 clips) en attendant l'épisode de l'utilisateur
- Résultat du test à blanc (17 clips Coco P3, 8 s chacun) : 82,6 s, 42 plans, moy. 1,97 s, synchro OK, −14,1 LUFS, 1er mot 0,15 s.
  Échecs dus à la matière : 5 plans > 4 s (pas de clip de réaction), 42 < 45 plans, 12 silences (assets/music et assets/ambiances vides).
  Avec un lit sonore de test (non livré) : 0 silence → la mécanique son marche.
- [ ] Utilisateur : déposer musiques / ambiances / bruitages libres de droits dans assets/
- [ ] Utilisateur : donner l'épisode (clips dans episodes/<serie>_<ep>/clips/ + script.md) → run.py, montrer EDL + rapport + planche
