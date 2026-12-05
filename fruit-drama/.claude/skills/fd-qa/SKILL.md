---
name: fd-qa
description: Contrôle qualité bloquant d'un épisode fruit drama monté — ffprobe (durée, format), détection des coupes, mouvement à l'ouverture, fin noire/grise, silences et saturation audio, planches contact à regarder, rapport qa_report.md. À lancer après chaque montage ; un épisode n'est jamais livré sans QA qui passe ET planches regardées.
---

# fd-qa — QA bloquante

## Lancer
`python3 .claude/skills/fd-qa/scripts/qa.py series/<serie>/episodes/<EP>` → `qa_report.md` + `planches/` ; code retour 1 = échec.

## Tests automatiques (échec = on ne livre pas)
| Test | Échec si |
|---|---|
| Durée | < 30 s ou **> 45 s** |
| Format | ≠ 1080×1920 |
| Rythme | plan moyen **> 3 s** ou un plan **> 4 s** (coupes = bornes du montage ∪ `scene > 0.3`) |
| Ouverture | image figée entre 0 et 1 s (différence inter-images moyenne < 1,5) |
| Fin | dernière image **noire ou grise** (luma ≤ 30 ou saturation ≤ 12) |
| Audio | silence **> 1 s** (< -40 dB) ou **saturation** (crête ≥ -0,1 dB) |

## Vérification humaine (obligatoire, en REGARDANT les planches avec Read)
- `hook_0-2s.png` : action dès la 1re image, accroche lisible, enjeu clair.
- `toutes_2s.png` : même design du héros partout (chiffre 5, sweat noir, tatouages violets), cadrages variés, pas de morphing.
- `sous-titres.png` : 1-3 mots, lisibles, rien dans la colonne des boutons ni sous 85 % de hauteur.
- `fin_3s.png` : révélation, coupe nette.
- Écouter / transcrire : voix humaines, pas de mot parasite (« Sous-titres réalisés par… » = hallucination whisper sur plan muet, ignorer).

Cocher la checklist humaine dans `qa_report.md`. En cas d'échec : corriger `shots.json` (fd-edit) ou refaire le clip (fd-shots), puis relancer.
