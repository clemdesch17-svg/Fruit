---
name: montage-fluide
description: Monter un épisode TikTok fruit drama d'environ 1 min 30 à partir des clips Grok Imagine de l'utilisateur (episodes/<serie>_<ep>/clips/01.mp4…) — on ne garde que le cœur de chaque clip, plans de 0,3 à 4 s, J/L-cuts, zéro blanc, réactions en voix off, punch-in sec, sous-titres mot par mot, −14 LUFS. Chaîne tools/ probe → analyse → edl → sound → subs → render → qa. À utiliser dès que l'utilisateur dépose des clips Grok à monter.
---

# montage-fluide — clips Grok → épisode ~90 s sans temps mort

Le problème n'est jamais les images, c'est le montage : on ne laisse JAMAIS tourner un clip Grok entier
(début figé, fin qui traîne, zoom lent, blanc après chaque réplique). On garde le cœur et on enchaîne.

## Règles (non négociables)
**Coupe**
1. Cœur du clip seulement : un clip de 6 s donne 1,5 à 3 s utiles.
2. Dialogue : entrée 0,10-0,20 s avant le 1er mot, sortie 0,10-0,20 s après le dernier.
3. Plan sans parole (réaction, insert) : 0,6-1,8 s. Action : 0,3-1,2 s, coupée PENDANT le mouvement.
4. **Aucun plan > 4 s** : réplique longue = 2 plans (le perso qui parle → la réaction de l'autre pendant que la voix continue).
5. Couper dans le mouvement (cut on action).

**Son** (50 % de la fluidité) — détail : skill `son-tiktok`
6. Zéro silence : ≤ 0,15 s entre deux répliques ; J-cut / L-cut en alternance (le son ne coupe jamais avec l'image sur un dialogue).
7. Lit sonore continu (ambiance + musique duckée), bruitages sur impacts, whoosh seulement sur les coupes d'action, −14 LUFS, TP ≤ −1.

**Image**
8. Aucun effet (filtre, glitch, shake). Zooms lents de Grok coupés/évités.
9. Seul zoom autorisé : punch-in SEC 110-120 % (2e angle d'un même clip), max 1 toutes les 15 s.
10. Jamais deux plans identiques d'affilée : large → serré → réaction → insert.

**Rythme ~90 s** : hook 0-2 s (plan le plus fort + réplique choc dès l'image 1, pas d'intro) · 45-60 plans, moyenne 1,5-2 s · action 0,5-1 s, répliques clés 2,5-3,5 s · fin = cliffhanger + « PARTIE 2 ? » sur la dernière réplique, jamais après un blanc.

## Structure
```
fruit-drama/
  episodes/<serie>/serie.json        # DA de la série : musique, ambiance, mots-clés, couleur, persos
  episodes/<serie>_<ep>/clips/       # 01.mp4, 02.mp4… (ordre = histoire)
                       script.md     # optionnel mais conseillé (corrige le texte des sous-titres)
                       work/  out/   # intermédiaires / final.mp4, edl.md, rapport.md, planche.jpg
  assets/sfx/ assets/music/ assets/ambiances/ assets/fonts/
  tools/                             # scripts (relançables un par un)
```

## Commandes (depuis fruit-drama/)
```bash
pip install faster-whisper noisereduce        # une fois (ffmpeg requis)
python3 tools/run.py episodes/<serie>_<ep>    # tout : probe → analyse → edl → sound → subs → render → qa
# ou étape par étape :
python3 tools/probe.py    episodes/<ep>   # inventaire + audio 48 kHz (débruité si serie.json "debruiter": true)
python3 tools/analyse.py  episodes/<ep>   # whisper mot par mot, zones mortes, zoom lent, pic de mouvement
python3 tools/edl.py      episodes/<ep> [--hook 07]   # EDL → work/edl.json + out/edl.md
python3 tools/sound.py    episodes/<ep>   # mix → work/mix.wav
python3 tools/subs.py     episodes/<ep>   # work/subs.ass
python3 tools/render.py   episodes/<ep>   # out/final.mp4 (un seul encodage, veryfast crf 18, AAC 192k)
python3 tools/qa.py       episodes/<ep>   # out/rapport.md + out/planche.jpg ; code 1 = non livrable
python3 tools/run.py episodes/<ep> --depuis sound   # après une correction À LA MAIN de work/edl.json
```

## Ce que fait edl.py
- Bloc = une réplique (mots whisper séparés de < 0,35 s) ou une action d'un clip. Blancs entre blocs supprimés (≈ 0,10 s entre deux voix).
- Coupe image décalée du son : J puis L en alternance (0,2 s).
- Bloc > 3,2 s découpé sur un blanc entre deux mots : 2e plan = **réaction d'un autre clip** (passage vivant sans parole, voix off), sinon **punch-in 115 %** (si le dernier date de ≥ 15 s), sinon pas de coupe (et alerte si > 4 s → générer une réaction).
- Deux phrases d'un même clip sans angle de rechange : la pause naturelle est gardée (pas de faux raccord).
- `--hook <clip>` : met la 1re réplique de ce clip en ouverture (flash-forward).

## Corriger l'EDL à la main
Ouvrir `out/edl.md` (lisible), modifier `work/edl.json` : `plans[]` (clip, v_in, duree, punch), `audio[].mots` (texte des sous-titres), `sfx[]` (ancre = n° de plan, decalage, type). Puis `--depuis sound`.

## Livraison
Jamais sans `qa-montage` qui passe + planche contact regardée. Montrer à l'utilisateur : `out/edl.md`, `out/rapport.md`, `out/planche.jpg`.
Si la QA échoue faute de matière (plans > 4 s, < 45 plans) : la liste « À générer en plus » du rapport → skill `shotlist-grok`.

## Interdits (lessons.md)
Pas d'image ni de voix fabriquée par code : on coupe, on mixe, on sous-titre les clips de l'utilisateur. Jamais d'écran noir de fin.
