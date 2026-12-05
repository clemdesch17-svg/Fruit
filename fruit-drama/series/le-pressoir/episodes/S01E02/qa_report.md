# QA — S01E02

**Verdict : ✅ PASSE**

**Durée : 53.20 s** (cible ~1 min) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 17 à 27.6 s |
| Plan moyen ≤ 3 s | ✅ | 1.83 s sur 29 plans |
| Aucun plan > 4 s | ✅ | max 3.20 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 3.43 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 46, saturation min 12 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -1.4 dB, moyenne -18.0 dB |

## Plans (29)

Coupes (s) : 2.0, 4.5, 5.3, 7.3, 8.0, 9.2, 11.6, 13.2, 15.6, 18.0, 18.9, 21.3, 22.7, 24.7, 26.1, 27.6, 29.6, 31.7, 32.7, 35.6, 36.6, 38.4, 41.1, 43.1, 44.5, 47.1, 49.1, 50.0

Durées : 2.0, 2.5, 0.8, 2.0, 0.7, 1.2, 2.4, 1.6, 2.4, 2.4, 0.9, 2.4, 1.4, 2.0, 1.4, 1.5, 2.0, 2.1, 1.0, 2.9, 1.0, 1.8, 2.7, 2.0, 1.4, 2.6, 2.0, 0.9, 3.2

## Planches contact

- `planches/hook_0-2s.png` — 0-2 s à 4 i/s (mouvement dès la 1re image, enjeu lisible)
- `planches/toutes_2s.png` — 1 image / 2 s (cohérence du héros, variété des cadrages)
- `planches/sous-titres.png` — bas d'écran 1 i/s (lisibilité, zone sûre)
- `planches/fin_3s.png` — 3 dernières secondes (coupe nette, pas d'écran de fin)

## Checklist humaine (à cocher après avoir REGARDÉ les planches)

- [x] On comprend qui est le héros en moins de 3 s
- [x] On comprend l'enjeu en moins de 2 s
- [ ] 2 personnages principaux maximum à l'écran à la fois — ⚠️ non : scènes de groupe à 4 (P02, P07, P09), tournées avant la règle
- [x] Le héros est identique dans tous les plans (marqueurs visuels présents)
- [ ] Aucun défaut IA visible — ⚠️ un policier humain en arrière-plan au début du combat (≈ 22,0-22,5 s, P06) ; à toi de dire si on recoupe (on perdrait « Descends si »)
- [x] Sous-titres lisibles et dans la zone sûre
- [x] L'épisode se comprend sans les précédents
- [x] Aucun texte « abonne-toi / like » qui prend l'écran à la fin
- [x] Le cliffhanger donne vraiment envie de voir la suite

## Observations (planches regardées)
- Hook : Figo tient la porte d'une main, la fissure violette s'ouvre dès 0,25 s, la poussière monte ; accroche « NIVEAU 5… / ET IL SOULÈVE ÇA ?! » lisible.
- 2 s : « UNE HEURE PLUS TÔT » puis le Durian empoigne Figo, ce qui fait comprendre le flash-forward.
- Le combat Grenad/Star (22-33 s) porte la relance : coup de poing, éclairs, coup de pied en plein milieu, puis le cri de Grenad.
- Figo : sticker 5, sweat noir et tatouages violets identiques ; ses yeux sont violets à 40 s et redeviennent normaux à 44 s (lueur qui retombe, ça passe).
- Fin : Star tient le téléphone, poing du Durian dans le casier, « …et ses amis. », coupe sèche ; « PARTIE 3 ? » en surimpression, pas de noir.
- Sous-titres : 1 à 3 mots, ÉCRASE, DEHORS, LABYRINTHE, VIOLETS, SAVOIR et PRESSE en jaune, hors de la colonne des boutons.
