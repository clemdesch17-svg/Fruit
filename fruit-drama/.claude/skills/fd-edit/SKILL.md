---
name: fd-edit
description: Montage d'un épisode fruit drama de 30-45 s à partir des clips validés — coupes serrées de 1 à 2,5 s, frame 1 en mouvement, accroche texte, sous-titres fd-captions, coupe nette sur le cliffhanger (pas d'écran de fin). Lit episodes/<EP>/shots.json et produit final.mp4 via scripts/edit.py. À utiliser dès qu'on assemble des clips en vidéo.
---

# fd-edit — montage 30-45 s

## Règles non négociables
- **Durée 30-45 s** (edit.py refuse de monter hors de cette plage).
- **Frame 1 = mouvement** : le 1er plan démarre au milieu d'une action (impact, vol, coup), jamais sur une pose.
- **Plans de 1 à 2,5 s** ; jamais > 4 s (edit.py refuse) ; plan moyen ≤ 3 s.
- **1 héros + 1 antagoniste** à l'écran ; les autres = figurants ≤ 2 s, sans sous-intrigue.
- **Enjeu compris en < 2 s** : image + champ `accroche` (2 lignes max, MAJUSCULES).
- **Coupe nette** sur le cliffhanger : pas de fondu, pas de carte noire, pas d'écran de fin. Seul « PARTIE N ? » en surimpression.
- **Compréhensible seul** : le héros est nommé et son chiffre est dit dans l'épisode.

## Étapes
1. Planche de chaque clip validé (`fps=2,tile=10x2`) + mots whisper (`rendus/partie-N/mots.json`).
2. Choisir les fenêtres `debut`/`fin` au dixième de seconde : entrer 0,1-0,3 s avant le 1er mot, sortir juste après le dernier. Une réplique trop longue → deux fenêtres (jump cut) ou on la coupe.
3. Écrire `episodes/<EP>/shots.json` (format fd-shots) : `clip` relatif au dossier série, `repliques` = **seulement** ce qui est dit dans la fenêtre, mot-clé en MAJUSCULES.
4. `python3 .claude/skills/fd-edit/scripts/edit.py <serie> <EP>` → `final.mp4` + `coupes.json`.
5. Lancer **fd-qa** immédiatement. Rien n'est livré sans QA qui passe.

## Structure type (35-40 s)
| Temps | Rôle | Contenu |
|---|---|---|
| 0-3 s | hook | action violente + accroche texte (l'enjeu) |
| 3-8 s | héros | nom + faiblesse (« niveau CINQ ») |
| 8-17 s | conflit | l'antagoniste menace / démontre sa force |
| 17-28 s | épreuve | le héros s'en sort de façon inattendue |
| 28-37 s | cliffhanger | révélation (œil violet) → coupe sèche |

## Checklist
- [ ] 30-45 s · aucun plan > 4 s · plan moyen ≤ 3 s
- [ ] 1er plan en mouvement + accroche lisible
- [ ] Sous-titres = texte exact, synchronisés
- [ ] Dernière image = révélation, pas de noir
