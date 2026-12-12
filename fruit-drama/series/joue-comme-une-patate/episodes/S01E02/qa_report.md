# QA — S01E02

**Verdict : ❌ ÉCHEC**

**Durée : 90.40 s** (cible 1:00-1:30) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 06 à 27.37 s |
| Plan moyen ≤ 3 s | ❌ | 5.65 s sur 16 plans |
| Aucun plan > 4 s | ❌ | max 7.50 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 2.50 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 66, saturation min 31 |
| Pas de silence > 1 s | ❌ | 49.86s (3.53s), 63.07s (1.05s) |
| Pas de saturation | ✅ | crête -1.3 dB, moyenne -19.0 dB |

## Plans (16)

Coupes (s) : 6.1, 10.6, 16.7, 21.8, 27.4, 33.4, 39.0, 44.5, 50.2, 53.4, 59.3, 65.0, 71.1, 76.5, 82.9

Durées : 6.1, 4.5, 6.1, 5.1, 5.6, 6.0, 5.6, 5.5, 5.7, 3.2, 5.9, 5.7, 6.1, 5.4, 6.4, 7.5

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
