---
description: Écrit le découpage (decoupage.json) et les prompts Grok (prompts.md) d'une partie, dans la DA de la série — usage : /ecris <histoire> P<n>
argument-hint: <histoire> P<n>
---

Écris la partie `$ARGUMENTS` avec le skill **fruit-drama-production-pack** (section « Dans ce projet »
et Règle d'or 3 d'abord, puis les étapes d'origine).

1. Lire `series/<histoire>/bible.json`, `casting.png` (positions), `da.json` (sinon : `/da` d'abord)
   et le script de la partie (`P<n>/script.md`, doc utilisateur ou `references/`). Script absent →
   l'écrire avec le skill fruit-drama-showrunner (étapes 3 et 4) et le faire valider.
2. Découpage : 35-45 plans, 85-95 s, rythme / caméra / transitions / signature de la DA, règle bouche,
   plans maîtres par scène, clips réutilisés → `series/<histoire>/P<n>/decoupage.json`.
3. `python3 montage/verifie_decoupage.py $ARGUMENTS` : zéro erreur, sinon corriger.
4. Prompts (sous-agents IMAGE et VIDÉO en parallèle) → `P<n>/prompts.md` : un bloc par plan dans
   l'ordre des id (« Part de : planche casting / image maître SCn »), images maîtres listées en
   premier dans l'ordre de génération, section « Clips voix » pour les répliques hors champ.
5. Contrôle à froid (sous-agent), corrections, puis montrer `decoupage.json` (tableau court) et les
   5 premiers blocs de prompts. Commit + push.
