# QA — S01E01

**Verdict : ❌ ÉCHEC**

**Durée : 86.90 s** (cible 1:00-1:30) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 10 à 37.47 s |
| Plan moyen ≤ 3 s | ❌ | 4.83 s sur 18 plans |
| Aucun plan > 4 s | ❌ | max 7.00 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 6.24 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 46, saturation min 16 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -1.3 dB, moyenne -19.1 dB |

## Plans (18)

Coupes (s) : 5.5, 11.0, 12.6, 14.5, 20.0, 26.1, 32.1, 33.7, 37.5, 43.0, 48.5, 54.5, 57.5, 62.5, 68.1, 73.7, 79.9

Durées : 5.5, 5.5, 1.6, 1.9, 5.5, 6.1, 6.0, 1.6, 3.8, 5.5, 5.5, 6.0, 3.0, 5.0, 5.6, 5.6, 6.2, 7.0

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
