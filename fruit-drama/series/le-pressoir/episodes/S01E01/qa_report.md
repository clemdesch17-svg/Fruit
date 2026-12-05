# QA — S01E01

**Verdict : ✅ PASSE**

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Durée 30-45 s | ✅ | 35.50 s |
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Plan moyen ≤ 3 s | ✅ | 2.09 s sur 17 plans |
| Aucun plan > 4 s | ✅ | max 3.80 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 5.79 (seuil 1,5) |
| Fin ni noire ni grise | ✅ | luma 65, saturation 22 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -0.5 dB, moyenne -17.1 dB |

## Plans (17)

Coupes (s) : 2.6, 3.3, 4.3, 7.3, 8.4, 11.0, 12.2, 14.9, 17.1, 19.2, 21.7, 23.6, 25.1, 27.2, 30.6, 34.4

Durées : 2.6, 0.7, 1.0, 3.0, 1.1, 2.6, 1.2, 2.7, 2.2, 2.1, 2.5, 1.9, 1.5, 2.1, 3.4, 3.8, 1.1

## Planches contact

- `planches/hook_0-2s.png` — 0-2 s à 4 i/s (mouvement dès la 1re image, enjeu lisible)
- `planches/toutes_2s.png` — 1 image / 2 s (cohérence du héros, variété des cadrages)
- `planches/sous-titres.png` — bas d'écran 1 i/s (lisibilité, zone sûre)
- `planches/fin_3s.png` — 3 dernières secondes (coupe nette, pas d'écran de fin)

## Checklist humaine (à cocher après avoir REGARDÉ les planches)

- [x] Frame 1 = action, pas de pose
- [x] Enjeu compris en < 2 s (texte + image)
- [x] 1 héros + 1 antagoniste clairement identifiés
- [x] Design du héros identique dans tous les plans
- [x] Sous-titres lisibles, 1-3 mots, pas dans la zone des boutons
- [x] Compréhensible seul, sans avoir vu d'autre épisode
- [x] Cliffhanger + coupe nette

## Observations (planches regardées)
- Hook : doigt du Durian sur le « 31 » puis pichenette à 0,5 s, vol à 1,5 s ; accroche « LE PLUS FAIBLE / FINIT PRESSÉ » lisible dès la 1re image.
- « Suivant. » démarre sur la patate tombée dans les cageots puis passe au gros plan du Durian : ça se lit comme une réaction, on garde.
- Figo : sticker 5, sweat noir et tatouages violets identiques dans tous les plans, pas de morphing.
- Sous-titres : 1 à 3 mots ; CINQ, PLUIE, QUALIFIÉ et FINALE en jaune ; hors de la colonne des boutons.
- Fin : main qui brille, puis gros plan des yeux violets (1,1 s) et coupe sèche ; « PARTIE 2 ? » en surimpression, sans écran noir.
- Point faible : le plan 3 (Figo seul, 3 s) est le plus statique. Le hook B (pressoir) serait plus fort, son prompt est dans script.md.
