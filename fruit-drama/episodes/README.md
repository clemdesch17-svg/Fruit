# Épisodes (chaîne « montage fluide »)

```
episodes/<serie>/serie.json          # DA de la série (un par série)
episodes/<serie>_<ep>/clips/         # clips Grok : 01.mp4, 02.mp4… (ordre = histoire)
episodes/<serie>_<ep>/script.md      # optionnel : répliques (corrige les sous-titres, sert à shotlist)
episodes/<serie>_<ep>/work/          # intermédiaires (non versionnés) — work/edl.json = EDL modifiable
episodes/<serie>_<ep>/out/           # final.mp4, edl.md, rapport.md, planche.jpg, shotlist.md
```

Lancer : `python3 tools/run.py episodes/<serie>_<ep>` (voir skill `montage-fluide`).

## serie.json (tous les champs sont optionnels)
| champ | rôle |
|---|---|
| `musique` / `ambiance` | préfixe du fichier dans `assets/music/` / `assets/ambiances/` |
| `couleur_mots_cles` | couleur des mots-clés (#RRGGBB, jaune par défaut) |
| `persos`, `mots_cles`, `pas_mots_cles` | mots à mettre (ou ne pas mettre) en jaune |
| `debruiter` | `true` = enlever le bourdonnement Grok (relancer probe) |
| `fin_texte`, `fin_duree` | carton final (« PARTIE 2 ? », 1,6 s) |
| `hook` | id de clip dont la 1re réplique ouvre l'épisode (flash-forward) |
| `subs_y`, `subs_taille` | position / taille des sous-titres |
| `persos_visuel`, `voix` | descriptions copiées dans les prompts de shotlist |
| `regles` | surcharge des règles de tools/fd.py (REGLES) |
| `cibles_qa` | surcharge des cibles QA (seulement sur décision de l'utilisateur) |

Un `serie.json` dans le dossier de l'épisode surcharge celui de la série.

`coco_p3test` = test à blanc de la chaîne sur les rushes de « Le coco qu'elle a jeté » P3 (liens vers series/le-mari-cache).
