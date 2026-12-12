# QA — S01E03

**Verdict : ❌ ÉCHEC**

**Durée : 91.20 s** (cible 1:00-1:30) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 08 à 32.07 s |
| Plan moyen ≤ 3 s | ❌ | 4.34 s sur 21 plans |
| Aucun plan > 4 s | ❌ | max 7.00 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 4.17 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 88, saturation min 32 |
| Pas de silence > 1 s | ❌ | 90.13s (1.04s) |
| Pas de saturation | ✅ | crête -1.3 dB, moyenne -19.2 dB |

## Plans (21)

Coupes (s) : 5.6, 10.0, 15.5, 18.2, 19.9, 26.1, 32.1, 37.8, 41.1, 46.3, 52.3, 57.8, 58.7, 63.4, 68.5, 73.1, 77.0, 78.9, 82.9, 84.2

Durées : 5.6, 4.4, 5.5, 2.7, 1.7, 6.2, 6.0, 5.7, 3.3, 5.2, 6.0, 5.5, 0.9, 4.7, 5.1, 4.6, 3.9, 1.9, 4.0, 1.3, 7.0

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
