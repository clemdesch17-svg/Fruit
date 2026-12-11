# QA — S01E01

**Verdict : ❌ ÉCHEC**

**Durée : 75.33 s** (cible 1:00-1:30) ✅

| Test bloquant | Résultat | Mesure |
|---|---|---|
| Format 1080×1920 | ✅ | 1080×1920 @ 30/1 |
| Aucun temps mort > 1,5 s (ni mouvement, ni réplique, ni coupe) | ✅ | aucun |
| Relance entre 25 et 35 s | ✅ | plan 09 à 29.37 s |
| Plan moyen ≤ 3 s | ❌ | 4.43 s sur 17 plans |
| Aucun plan > 4 s | ❌ | max 6.00 s |
| Ouverture en mouvement (0-1 s) | ✅ | diff. moyenne 4.13 (seuil 1,5) |
| 2 dernières s ni noires ni grises | ✅ | luma min 99, saturation min 19 |
| Pas de silence > 1 s | ✅ | aucun |
| Pas de saturation | ✅ | crête -1.2 dB, moyenne -19.6 dB |

## Plans (17)

Coupes (s) : 1.5, 3.1, 6.7, 11.7, 16.2, 20.1, 24.6, 29.4, 34.7, 40.4, 45.4, 47.1, 53.1, 58.7, 64.1, 69.7

Durées : 1.5, 1.6, 3.6, 5.0, 4.5, 3.9, 4.5, 4.8, 5.3, 5.7, 5.0, 1.7, 6.0, 5.6, 5.4, 5.6, 5.6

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

## Écarts acceptés (décision série)
- « Plan moyen ≤ 3 s » et « Aucun plan > 4 s » : KO assumés. Règle de la série validée par l'utilisateur : une réplique complète de 12-15 mots par clip de 6 s (sinon « on va s'endormir »). Chaque plan long porte une réplique du début à la fin, sans temps mort (contrôle temps morts : OK).
- Planches regardées : notification Pino lisible au-dessus du téléphone (45,4-47,1 s), carte « M. PRUNEAU » sur la caisse floutée, paquet de chips C02 flouté, « PARTIE 2 ? » sur le dernier plan.
