# Rapport QA — coco_p3test

**Verdict : ❌ NON LIVRABLE — corriger puis re-rendre**

| Mesure | Résultat | Cible | |
|---|---|---|---|
| Durée totale | 82.6 s | 80–100 s | ✅ |
| Nombre de plans | 42 (coupes détectées : 42) | ≥ 45 | ❌ |
| Durée moyenne d'un plan | 1.97 s | 1.5–2.2 s | ✅ |
| Plan le plus long | 5.43 s (n° 22) | ≤ 4.0 s | ❌ |
| Silences > 0,25 s (−35 dB) | 12 | 0 | ❌ |
| Loudness intégrée | -14.1 LUFS (true peak -1.3 dB) | −14 ± 1 LUFS, TP ≤ −1 | ✅ |
| Plans consécutifs quasi identiques | 0 | 0 | ✅ |
| Premier mot prononcé | 0.15 s | < 0.5 s | ✅ |
| Synchro lèvres (plans où le perso parle) | 0 plan(s) décalé(s) | 0 | ✅ |

Planche contact : `out/planche.jpg` (1 image / 1,5 s). EDL : `out/edl.md`.

## Son

- ⚠ pas de musique (dépose un fichier dans assets/music/)
- ⚠ pas d'ambiance (dépose un fichier dans assets/ambiances/)

## Silences

- 14.65 → 15.05 s (0.40 s)
- 16.08 → 16.35 s (0.27 s)
- 27.59 → 28.01 s (0.42 s)
- 37.80 → 38.24 s (0.44 s)
- 38.92 → 39.35 s (0.43 s)
- 41.27 → 41.59 s (0.32 s)
- 63.29 → 63.61 s (0.32 s)
- 69.99 → 70.48 s (0.48 s)
- 73.84 → 74.67 s (0.83 s)
- 75.46 → 76.88 s (1.42 s)
- 78.50 → 78.82 s (0.32 s)
- 82.30 → 82.58 s (0.28 s)

## Alertes de l'EDL

- plan 12 (04_C03) : plan de 4.5 s > 4.0 s : aucune réaction dispo → générer un plan de réaction
- plan 22 (08_C06) : plan de 5.4 s > 4.0 s : aucune réaction dispo → générer un plan de réaction
- plan 32 (12_C10) : plan de 4.5 s > 4.0 s : aucune réaction dispo → générer un plan de réaction
- plan 34 (13_C10b) : plan de 4.4 s > 4.0 s : aucune réaction dispo → générer un plan de réaction
- plan 40 (16_C13) : plan de 5.1 s > 4.0 s : aucune réaction dispo → générer un plan de réaction

## Clips à regénérer / problèmes

- **04_C03** : voix peu claire (whisper hésite sur : C'est, Tuit,)
- **08_C06** : texte entendu loin du script (accord 53%) : « Il est busy mon chéri, ce soir on dort dans une villa avec piscine. »
- **17_C14** : zoom lent sur 5.8 s; voix peu claire (whisper hésite sur : Et, Ses)

## À générer en plus

- 5 plan(s) > 4 s faute d'angle de rechange : générer un clip de RÉACTION muet (3-4 s, l'autre perso écoute) pour : 04_C03, 08_C06, 12_C10, 13_C10b, 16_C13
- 42 plans < 45 : il manque des clips courts (inserts, réactions, plans larges) — viser 35-50 clips Grok de 3-6 s (tools/shotlist.py)
