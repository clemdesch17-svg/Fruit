# Sons de la chaîne de montage (libres de droits uniquement)

- `music/`     : musiques (wav/mp3/m4a). serie.json `"musique": "tension"` → 1er fichier qui commence par « tension ».
- `ambiances/` : fonds sonores continus (stade, vestiaire, rue, pluie, interieur…). serie.json `"ambiance": "stade"`.
- `sfx/`       : bruitages nommés par type : `whoosh_*.wav`, `impact_*.wav`, `chute_*.wav`, `porte_*.wav`, `pas_*.wav`.
  L'EDL place `whoosh` + `impact` sur chaque plan d'action ; ajoute d'autres types à la main dans `work/edl.json` → `sfx[]`.
- `fonts/`     : Anton (sous-titres).

Rien n'est synthétisé par code : sans fichier, le rapport QA le signale.
