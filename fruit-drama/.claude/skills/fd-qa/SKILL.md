---
name: fd-qa
description: Contrôle qualité bloquant d'un épisode fruit drama monté — ffprobe (durée ~1 min), temps morts > 1,5 s, relance 25-35 s, détection des coupes, mouvement à l'ouverture, fin noire/grise, silences et saturation audio, planches contact à regarder, rapport qa_report.md. À lancer après chaque montage ; un épisode n'est jamais livré sans QA qui passe ET planches regardées.
---

# fd-qa — QA bloquante

## Lancer
`python3 .claude/skills/fd-qa/scripts/qa.py series/<serie>/episodes/<EP>` → `qa_report.md` + `planches/` ; code retour 1 = échec.

## Tests automatiques (échec = on ne livre pas)
| Test | Échec si |
|---|---|
| Durée | **alerte** (pas un échec) si < 40 s ou > 75 s : justification obligatoire (`justification_duree` dans shots.json) |
| Temps morts | un passage **> 1,5 s** sans mouvement, sans réplique et sans changement de plan |
| Relance | rien de fort entre **25 et 35 s** (plan `role: relance` ou pic de mouvement net) |
| Rythme | plan moyen **> 3 s** ou un plan **> 4 s** (coupes = bornes du montage ∪ `scene > 0.3`) |
| Ouverture | image figée entre 0 et 1 s |
| Fin | une des **2 dernières secondes** noire ou grise (luma ≤ 30 ou saturation ≤ 12) ; texte « abonne-toi/like » plein écran (vérif. humaine) |
| Audio | silence **> 1 s** (< -40 dB) ou **saturation** (crête ≥ -0,1 dB) |

## Vérification humaine (obligatoire, en REGARDANT les planches avec Read)
- `hook_0-2s.png` : action dès la 1re image, accroche lisible, enjeu clair.
- `toutes_2s.png` : même design du héros partout (chiffre 5, sweat noir, tatouages violets), cadrages variés, pas de morphing.
- `sous-titres.png` : 1-3 mots, lisibles, rien dans la colonne des boutons ni sous 85 % de hauteur.
- `fin_3s.png` : révélation, coupe nette.
- Écouter / transcrire : voix humaines, pas de mot parasite (« Sous-titres réalisés par… » = hallucination whisper sur plan muet, ignorer).

Cocher la checklist humaine dans `qa_report.md`. En cas d'échec : corriger `shots.json` (fd-edit) ou refaire le clip (fd-shots), puis relancer.

Si un critère bloquant échoue : retour à l'étape concernée **et** une ligne dans `tasks/lessons.md`.
