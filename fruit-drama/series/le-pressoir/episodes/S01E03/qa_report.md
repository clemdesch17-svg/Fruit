# QA — S01E03

**Verdict : ✅ PASSE**

**Durée : 52.30 s** (cible ~1 min) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 13 à 23.03 s |
| Plan moyen ≤ 3 s | ✅ | 1.94 s sur 27 plans |
| Aucun plan > 4 s | ✅ | max 3.50 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 3.62 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 48, saturation min 15 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -1.2 dB, moyenne -16.4 dB |

## Plans (27)

Coupes (s) : 2.0, 3.8, 5.3, 6.8, 8.4, 9.1, 10.7, 12.8, 14.9, 17.4, 20.0, 23.0, 26.5, 28.5, 30.2, 31.8, 33.8, 36.2, 37.6, 39.1, 40.7, 42.4, 44.7, 46.7, 48.9, 50.7

Durées : 2.0, 1.8, 1.5, 1.5, 1.6, 0.7, 1.6, 2.1, 2.1, 2.5, 2.6, 3.0, 3.5, 2.0, 1.7, 1.6, 2.0, 2.4, 1.4, 1.5, 1.6, 1.7, 2.3, 2.0, 2.2, 1.8, 1.6

## Planches contact

- `planches/hook_0-2s.png` — 0-2 s à 4 i/s (mouvement dès la 1re image, enjeu lisible)
- `planches/toutes_2s.png` — 1 image / 2 s (cohérence du héros, variété des cadrages)
- `planches/sous-titres.png` — bas d'écran 1 i/s (lisibilité, zone sûre)
- `planches/fin_3s.png` — 3 dernières secondes (coupe nette, pas d'écran de fin)

## Checklist humaine (à cocher après avoir REGARDÉ les planches)

- [ ] On comprend qui est le héros en moins de 3 s
- [ ] On comprend l'enjeu en moins de 2 s
- [ ] 2 personnages principaux maximum à l'écran à la fois
- [ ] Le héros est identique dans tous les plans (marqueurs visuels présents)
- [ ] Aucun défaut IA visible (mains, visages qui changent, texte illisible dans le décor)
- [ ] Sous-titres lisibles et dans la zone sûre
- [ ] L'épisode se comprend sans les précédents
- [ ] Aucun texte « abonne-toi / like » qui prend l'écran à la fin
- [ ] Le cliffhanger donne vraiment envie de voir la suite
