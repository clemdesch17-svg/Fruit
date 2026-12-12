---
name: direction-artistique
description: "Direction artistique (DA) d'une série fruit drama : series/<histoire>/da.json (image, caméra, rythme, transitions, sous-titres, son, habillage, signature). Elle sert aux prompts et aux sous-titres ; elle ne modifie jamais l'image au montage. Commande /da <histoire> : 2 DA proposées avec image de test (prompt Grok) et extrait monté de 10 s, l'utilisateur choisit."
---

# Direction artistique d'une série

Chaque série a sa DA, comme une vraie série : la même lumière, la même couleur, le même rythme
et les mêmes sous-titres d'une partie à l'autre. Elle vit dans `series/<histoire>/da.json`.

## Qui la lit
**La DA ne modifie jamais l'image au montage** (décision de l'utilisateur) : aucun étalonnage,
aucun filtre, aucun zoom. Les clips gardent les couleurs que Grok leur a données ; la lumière et
la palette de la série passent par les prompts.

| Qui | Ce qu'il en prend |
|---|---|
| `/ecris`, `/refais` (skill fruit-drama-production-pack) | `image` (bloc collé dans CHAQUE prompt image) ; `camera.favoris` / `interdits` (prompts vidéo) ; `rythme` ; `transitions` ; `son` (pistes de musique et sons signature écrits dans le découpage) ; `signature` |
| `montage/verifie_decoupage.py` | rythme, transitions autorisées, min éclairs, max flash, sons signature présents |
| `/monte` (`montage/monte_episode.py`) | **seulement les textes** : `sous_titres` (police, taille, couleurs, position, animation, mot clé coloré par personnage via `signature`) et `habillage` (texte, couleur et police de la carte de fin) |
| `/controle` | rythme et éclairs de la DA |

Toute clé absente prend la valeur par défaut de `montage/da.py` (`DEFAUT`).

## Schéma
```json
{
 "nom": "foot dramatique", "resume": "une phrase",
 "image": {"style": "…", "palette": ["3 ou 4 couleurs"], "lumiere": "lumière dominante", "bloc_prompt": null},
 "camera": {"favoris": ["…"], "interdits": ["…"]},
 "rythme": {"duree_moyenne": 2.3, "tolerance": 0.25},
 "transitions": {"autorisees": ["coupe", "eclair", "flash_blanc"],
                 "regles": {"eclair": "…", "flash_blanc": "…"}, "min_eclairs": 3, "max_flash_blanc": 2},
 "sous_titres": {"police": "Anton", "taille": 134, "couleur_texte": "#FFFFFF", "couleur_mot_cle": "#39FF14",
                 "position": 0.667, "animation": "pop | fondu | glisse | aucune"},
 "son": {"musique": ["dossiers de assets/musique"], "musique_par_defaut": "epique",
         "sfx_signature": ["catégories de assets/sfx"]},
 "habillage": {"carte_fin": "PARTIE {n}", "couleur_titre": "#FFD24A", "police_titre": "Anton", "miniature": "…"},
 "signature": [
   {"type": "ouverture", "description": "…"},
   {"type": "son", "quand": "ouverture | silence_avant | eclair | fin", "sfx": "heartbeat", "gain_db": -8},
   {"type": "mot_cle_locuteur", "locuteurs": ["m_golden"], "couleur": "#FFD700"}
 ]
}
```
Repères de rythme : thriller 2,0 s ; action / sport 2,2-2,3 s ; drame familial 2,6 s ; romance 2,8 s.
Les niveaux (musique -18 dB sous les voix, ambiance des clips -12 dB) sont fixes au montage.

## Commande `/da <histoire>`
1. Lire `series/<histoire>/bible.json` (et `bible.md`, le doc ou `references/` s'ils existent),
   `da.json` s'il existe déjà, et les skills `fruit-drama-plans-par-genre`, `fruit-drama-look-cinema`.
2. Écrire **2 DA vraiment différentes** (pas deux nuances : lumière, palette, cadrages, rythme,
   sous-titres et musique opposés), adaptées au genre de la série : `series/<histoire>/da/propositions/A.json` et
   `B.json`. Si l'utilisateur a déjà décrit sa DA, A = sa description, B = l'alternative la plus
   intéressante.
3. Pour chacune :
   - le prompt Grok de l'image de test, même scène pour les deux (mêmes personnages, même décor) :
     `python3 montage/da.py <histoire> --da da/propositions/A.json --prompt-test --persos <id> <id> --decor <id>`
     → enregistré dans `da/propositions/A_prompt_image.txt` ;
   - l'extrait monté de 10 s sur des clips déjà tournés de la série (vraie réplique Grok, éclair,
     flash, carte de fin). Les couleurs des clips n'y changent pas : l'extrait montre le rythme,
     les sous-titres, la musique et la carte ; la différence d'image se juge sur l'image de test :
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
- La DA ne change pas les règles de la chaîne (85-95 s, règle bouche, 9 types…) ; elle les règle.
- Une partie déjà publiée garde sa DA : changer de DA en cours de série se dit à l'utilisateur.
