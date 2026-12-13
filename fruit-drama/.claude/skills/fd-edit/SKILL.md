---
name: fd-edit
description: (Ancienne méthode, plans choisis à la main via shots.json — pour des clips Grok à monter en ~90 s fluide, utiliser montage-fluide.) Montage d'un épisode fruit drama d'environ 1 minute à partir des rushes de l'utilisateur (episodes/<ID>/rushes/) — inventaire ffprobe, planches 4 i/s à regarder, choix des meilleurs passages et des variantes, coupes dans le mouvement (1-2,5 s), sous-titres fd-captions, coupe nette sur le cliffhanger, edit/montage.md. Scripts rushes.py + edit.py. À utiliser dès que l'utilisateur dépose ou envoie des clips.
---

# fd-edit — monter à partir de MES rushes

## Règles
- Durée **1:00-1:30 (60-90 s)** : elle suit l'histoire. **Aucune seconde morte.** Si l'histoire tient en moins, on ne rallonge pas : on liste les plans à générer en plus (avec prompts) dans `prompts/LISTE_PLANS.md`.
- **Frame 1 = mouvement/choc**, accroche texte (`accroche`) si l'enjeu n'est pas évident.
- Plans de **1 à 2,5 s** ; 3-4 s seulement pour un gros plan émotion ou une réplique longue ; > 4 s refusé par edit.py.
- **Couper dans le mouvement** (cut on action), jamais après la fin du geste. Toujours couper les frames figées / le morphing du début et de la fin des clips IA.
- Coupes sèches ; flash blanc (`"transition": "flash"`) ou whip pan seulement sur un impact. Punch-in 5-10 % (`"punch": 1.08`) sur les répliques fortes.
- **Logo réel visible (ex. virgule sur les baskets de Figo)** : 1) choisir une fenêtre où il est hors cadre ; 2) sinon `"flou": [[x, y, l, h, t0, t1]]` (coords 1080x1920, t0/t1 en secondes du rush source) → filtre delogo ; vérifier sur une planche recadrée.
- **Dernière frame = pic du cliffhanger**, coupe nette, aucun écran de fin (seul « PARTIE N ? » en surimpression). Option boucle : dernière image en écho de la première.
- 1 héros + 1 antagoniste à l'écran ; secondaires ≤ 2 qui parlent.

## Étapes
1. **Inventaire** : `python3 .claude/skills/fd-edit/scripts/rushes.py <serie> <EP>` → `edit/rushes.md` (durée, résolution, fps, audio, paroles whisper) + plans manquants.
2. **Analyse** : REGARDER chaque `edit/planches_rushes/<clip>.png` (4 i/s) : meilleur passage, frames mortes, défauts IA (mains, visage qui change, objets qui fondent) → couper autour ou prendre la variante.
3. **Variantes** : pour `P01` / `P01b`, garder la meilleure, raison en une ligne (`raison`).
4. **Fenêtres** : `debut`/`fin` au dixième (entrer 0,1-0,3 s avant le 1er mot, sortir juste après le dernier) ; `repliques` = seulement ce qui est dit dans la fenêtre, mot-clé en MAJUSCULES.
5. `python3 .claude/skills/fd-edit/scripts/edit.py <serie> <EP>` → `final.mp4`, `coupes.json`, `edit/montage.md` (ordre, clip, entrée, sortie, durée, raison).
6. Lancer **fd-qa** immédiatement.

## shots.json (champs lus par edit.py)
`{"partie", "total", "accroche": "L1|L2", "justification_duree": "", "plans": [{"id", "role", "clip": "P06.mp4", "debut", "fin", "repliques": [{"perso", "texte"}], "raison", "punch", "flou", "transition", "texte_ecran"}]}`

## Export
H.264 1080×1920 30 i/s, AAC 48 kHz, `-movflags +faststart`, loudnorm -14 LUFS (fait par `pipeline/montage.py`). Fichiers intermédiaires (listes concat) plutôt que la substitution de processus bash.

## Exemples
- ✅ Garder 1,6 s d'un clip de 10 s : de l'impact à la réaction, entrée en plein mouvement.
- ❌ Garder les 10 s d'un clip parce qu'« il est beau » ; ajouter un plan large muet pour atteindre 1 minute.

## Checklist
- [ ] Planches de tous les rushes regardées · variantes choisies et justifiées
- [ ] ~1 min sans seconde morte · relance vers 25-35 s · aucun plan > 4 s
- [ ] 1er plan en mouvement · dernière image = cliffhanger, pas de noir
- [ ] `edit/montage.md` rempli
