---
name: direction-artistique
description: "Direction artistique (DA) d'une série fruit drama : series/<histoire>/da.json (image, étalonnage, caméra, rythme, transitions, sous-titres, son, habillage, signature), lue par /ecris, /refais et /monte. Commande /da <histoire> : 2 DA proposées avec image de test (prompt Grok) et extrait monté de 10 s, l'utilisateur choisit."
---

# Direction artistique d'une série

Chaque série a sa DA, comme une vraie série : la même lumière, la même couleur, le même rythme
et les mêmes sous-titres d'une partie à l'autre. Elle vit dans `series/<histoire>/da.json`.

## Qui la lit
| Qui | Ce qu'il en prend |
|---|---|
| `/ecris`, `/refais` (skill fruit-drama-production-pack) | `image.bloc_prompt` (ou style + palette + lumière) dans CHAQUE prompt image ; `camera.favoris` / `interdits` ; `rythme` ; `transitions` (autorisées, règles, min éclairs, max flash) ; `son` (pistes, sfx signature) ; `signature` |
| `montage/verifie_decoupage.py` | rythme, transitions autorisées, min éclairs, max flash |
| `/monte` (`montage/monte_episode.py`) | `etalonnage` (avant l'agrandissement), `sous_titres`, `son` (musique par défaut, niveaux), `habillage` (carte de fin, couleur et police du titre), `signature` (sons récurrents, couleur de mot clé par personnage), caméra interdite (push-in / zoom punch / ralenti) |
| `/controle` | rythme et éclairs de la DA |

Toute clé absente prend la valeur par défaut de `montage/da.py` (`DEFAUT`) : une série sans
da.json se monte comme avant.

## Schéma
```json
{
 "nom": "foot dramatique", "resume": "une phrase",
 "image": {"style": "…", "palette": ["3 ou 4 couleurs"], "lumiere": "lumière dominante", "bloc_prompt": null},
 "etalonnage": {"contraste": 1.08, "saturation": 1.12, "luminosite": 0.0, "gamma": 1.0,
                "ombres": {"r": -0.03, "g": 0, "b": 0.06}, "hautes_lumieres": {"r": 0.07, "g": 0.03, "b": -0.05},
                "grain": 3, "vignette": true},
 "camera": {"favoris": ["…"], "interdits": ["…"]},
 "rythme": {"duree_moyenne": 2.3, "tolerance": 0.25},
 "transitions": {"autorisees": ["coupe", "eclair", "flash_blanc"],
                 "regles": {"eclair": "…", "flash_blanc": "…"}, "min_eclairs": 3, "max_flash_blanc": 2},
 "sous_titres": {"police": "Anton", "taille": 134, "couleur_texte": "#FFFFFF", "couleur_mot_cle": "#39FF14",
                 "position": 0.667, "animation": "pop | fondu | glisse | aucune"},
 "son": {"musique": ["dossiers de assets/musique"], "musique_par_defaut": "epique",
         "musique_sous_voix_db": -18, "ambiance_db": -12, "sfx_signature": ["catégories de assets/sfx"]},
 "habillage": {"carte_fin": "PARTIE {n}", "couleur_titre": "#FFD24A", "police_titre": "Anton", "miniature": "…"},
 "signature": [
   {"type": "ouverture", "description": "…"},
   {"type": "son", "quand": "ouverture | silence_avant | eclair | fin", "sfx": "heartbeat", "gain_db": -8},
   {"type": "mot_cle_locuteur", "locuteurs": ["m_golden"], "couleur": "#FFD700"}
 ]
}
```
Repères de rythme : thriller 2,0 s ; action / sport 2,2-2,3 s ; drame familial 2,6 s ; romance 2,8 s.
`camera.interdits` contenant « push-in », « zoom punch » ou « ralenti » coupe aussi ces effets au montage.

## Commande `/da <histoire>`
1. Lire `series/<histoire>/bible.json` (et `bible.md`, le doc ou `references/` s'ils existent),
   `da.json` s'il existe déjà, et les skills `fruit-drama-plans-par-genre`, `fruit-drama-look-cinema`.
2. Écrire **2 DA vraiment différentes** (pas deux nuances : lumière, palette, rythme, sous-titres et
   musique opposés), adaptées au genre de la série : `series/<histoire>/da/propositions/A.json` et
   `B.json`. Si l'utilisateur a déjà décrit sa DA, A = sa description, B = l'alternative la plus
   intéressante.
3. Pour chacune :
   - le prompt Grok de l'image de test, même scène pour les deux (mêmes personnages, même décor) :
     `python3 montage/da.py <histoire> --da da/propositions/A.json --prompt-test --persos <id> <id> --decor <id>`
     → enregistré dans `da/propositions/A_prompt_image.txt` ;
   - l'extrait monté de 10 s sur des clips déjà tournés de la série (vraie réplique Grok, gros plan,
     insert, éclair, flash, carte de fin) :
     `python3 montage/extrait_da.py <histoire> --da series/<histoire>/da/propositions/A.json --sortie series/<histoire>/da/propositions/A_extrait.mp4`
     (sans clip dans la série : sauter l'extrait et le dire) ;
   - une capture comparée des deux extraits (même instant, côte à côte).
4. Présenter : nom + une phrase par DA, les différences clés (tableau court), le prompt image à
   coller dans Grok, les deux extraits et la capture (SendUserFile). Demander laquelle garder ou
   quoi mélanger. **Une seule question.**
5. Au choix : copier la proposition en `series/<histoire>/da.json` (garder l'ancienne en
   `da.json.ancien`), relancer `python3 montage/da.py <histoire>` (aucun avertissement),
   commit + push.

## Règles
- Pas de vraie marque, de vrai club, de vraie police payante : polices libres (Anton, Bebas Neue,
  Montserrat, Oswald) et couleurs en hex.
- Le grain va de 0 à 8 ; au-delà, l'encodage grossit et l'image bave.
- La DA ne change pas les règles de la chaîne (85-95 s, règle bouche, 9 types…) ; elle les règle.
- Une partie déjà publiée garde sa DA : changer de DA en cours de série se dit à l'utilisateur.
