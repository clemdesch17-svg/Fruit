# QA — S01E02

**Verdict : ❌ ÉCHEC**

**Durée : 99.10 s** (cible 1:00-1:30) — ⚠️ ALERTE hors 55-95 s. Justification : 17 répliques complètes de 12-15 mots (règle série : une réplique entière par clip de 6 s)

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 07 à 33.81 s |
| Plan moyen ≤ 3 s | ❌ | 5.83 s sur 17 plans |
| Aucun plan > 4 s | ❌ | max 7.40 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 2.30 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 67, saturation min 32 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -1.2 dB, moyenne -18.5 dB |

## Plans (17)

Coupes (s) : 5.3, 11.2, 16.8, 22.2, 27.5, 33.8, 39.5, 45.0, 50.5, 57.9, 63.8, 69.3, 75.1, 80.8, 86.5, 92.1

Durées : 5.3, 5.9, 5.6, 5.4, 5.3, 6.3, 5.7, 5.5, 5.5, 7.4, 5.9, 5.5, 5.8, 5.7, 5.7, 5.6, 7.0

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
