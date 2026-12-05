---
name: fd-hook
description: Porte de qualité des 2 premières secondes d'un épisode fruit drama — grille de 5 critères (mouvement dès la frame 1, visage expressif, enjeu visible, texte d'accroche 3-6 mots, son d'impact < 0,5 s), interdits et astuce in medias res. À utiliser pour valider ou réécrire l'ouverture d'une vidéo.
---

# fd-hook — les 2 premières secondes

## Grille (valide si ≥ 3 critères sur 5)
1. **Mouvement dès la frame 1** (coup, chute, projection, course, explosion).
2. **Visage expressif** en gros plan ou plan moyen (colère, peur, choc).
3. **Enjeu visible** (pressoir, ring, foule, menace physique).
4. **Texte d'accroche** à l'écran, 3 à 6 mots, MAJUSCULES (« LE PLUS FAIBLE FINIT EN JUS ») — champ `accroche` de `shots.json` (lignes séparées par `|`).
5. **Son d'impact** dans les 0,5 premières secondes (coup, cri, whoosh, basse).

## Interdits
Plan large statique · paysage · perso immobile qui regarde la caméra · logo · titre de série en ouverture · première réplique après 1 s de silence.

## Astuces
- **In medias res** : ouvrir sur le climax (≤ 2 s) puis « 10 SECONDES PLUS TÔT… ».
- Au montage, entrer dans un clip **au milieu du mouvement** (pas au début du clip Grok, souvent plus calme).
- Prompt Grok du plan hook : `The action starts at the very first frame` + impact dans la tranche 0-1 s + son d'impact `at the very first frame`.

## Exemples
- ✅ 0 s : un fruit projeté dans le pressoir, gerbe de jus, cri de la foule, texte « LE PLUS FAIBLE FINIT EN JUS » ; 1,5 s : coupe sur Figo impassible → 5/5.
- ✅ Pichenette du Durian, la patate s'envole + texte → 4/5 (pas de son d'impact fort à 0,2 s).
- ❌ Plan large d'une patate et d'un durian debout, premier mot à 2 s (« Pathétique. ») → 0/5.

## Sortie
Dans `script.md` : les 3 hooks proposés, la grille cochée pour chacun (x/5), le choix motivé.
