---
name: montage-episode
description: Monter automatiquement une partie de série TikTok fruit drama à partir de series/<histoire>/P<n>/decoupage.json, des clips Grok (voix comprises : toutes les voix viennent de Grok) — « monte <histoire> P<n> », « monte joue-comme-une-patate P3 », « remonte la partie ». Lance montage/monte_episode.py (grammaire TRAPPED : plans de 1,5-3 s, éclairs, sous-titres karaoké mot vert, ducking, -14 LUFS), puis le contrôle. Remplace fd-edit pour toute partie qui a un decoupage.json.
---

# montage-episode — « monte <histoire> P<n> »

Tout est dans `fruit-drama/montage/` (doc : `montage/README.md`). La grammaire est
**non négociable** et codée dans `montage/commun.py` + `montage/grammaire.py`.

## Déroulé
1. **Vérifier le dossier** `fruit-drama/series/<histoire>/P<n>/` : `decoupage.json`, `clips/`,
   `voix.json` (écrit par /range : source de chaque réplique), `voix/` (répliques hors champ).
   La DA de la série (`series/<histoire>/da.json`, skill direction-artistique) règle l'étalonnage,
   les sous-titres, la musique, la carte de fin et les sons signature ; sans da.json, les défauts
   de `montage/da.py` s'appliquent (Anton 134, mot clé #39FF14, « PARTIE N » blanc).
2. **Lancer** (en arrière-plan, 1 à 10 min selon le nombre de plans) :
   ```bash
   cd fruit-drama && python3 montage/monte_episode.py <histoire> P<n>
   ```
   Le contrôle (`controle_episode.py`) est lancé automatiquement à la fin.
3. **Si le découpage est refusé** (code 2, fichier `export/P<n>_grammaire.md`) : NE PAS corriger
   l'histoire soi-même. Transmettre la liste (id du plan + correction) à l'utilisateur pour
   le créatif. `--forcer` seulement si l'utilisateur le demande explicitement.
4. **Regarder** `export/P<n>_planche.jpg` (Read) et lire `export/P<n>_rapport.md`.
5. **Livrer** à l'utilisateur : `export/P<n>_final.mp4`, la planche, le rapport (SendUserFile),
   avec en 3-5 lignes : durée, nombre de plans, KO restants, éléments MANQUANTS, banques vides.
6. Commit + push (jamais `build/`, déjà ignoré).

## Ce que le script fait seul (ne pas refaire à la main)
- in/out automatiques : 0,3 s jetées au début et à la fin ; réplique à l'écran → in 0,15 s avant
  la phrase dans le clip ; plan sans voix → la portion qui bouge le plus.
- Push-in 100→106 % si le clip est presque immobile (`camera: auto`), zoom_punch, ralenti
  minterpolate, flashback N&B + grain + vignette, flash blanc, éclair whip-pan + whoosh.
- Réplique à l'écran : le son entier du clip du plan, calé sur l'image (synchro native), prolongé
  après la coupe jusqu'à la fin de la phrase (L-cut) ; chevauchement avec la réplique d'avant signalé.
- Réplique hors champ : `voix/<id>.wav` (clip voix nettoyé), J-cut (0,2 s), ≤ 0,25 s entre deux
  répliques, `silence_avant` respecté, échos (réverb, -6 dB). Toutes les voix à -16 LUFS.
- Ambiance des autres clips à -12 dB sous la musique (suit le ducking) ; flashbacks muets.
- Sous-titres : alignement forcé faster-whisper sur le son Grok avec le texte du découpage,
  1-3 mots, MAJUSCULES, mot vert = le mot écrit en MAJUSCULES dans `texte`. Taux de mots reconnus
  par voix dans le rapport (🔴 < 85 % = à régénérer dans Grok). Secours « énergie » signalé.
- Musique tirée au hasard dans `assets/musique/<dossier>/`, ducking sur la voix, SFX tirés
  dans `assets/sfx/<catégorie>/` ; banque vide → montage sans, signalé.
- Clip ou voix absent → carton gris « MANQUANT <id> », listé dans le rapport.
- Mix final -14 LUFS intégré, true peak ≤ -1 dBTP ; export 1080×1920, 30 i/s, H.264 CRF 18.

## Pièges connus
- Upscale : Lanczos. Real-ESRGAN (animevideov3) testé le 12/12/2026 : plus net mais
  1,7 s/image (source 384 px) à 5,1 s/image (704 px) sur CPU → 1 à 3 h par partie : refusé.
- whisper ne reçoit PAS le texte en initial_prompt (il le recopierait sur un son sans parole).
- Ne jamais dire « c'est prêt » sans avoir regardé la planche et lu le rapport.
