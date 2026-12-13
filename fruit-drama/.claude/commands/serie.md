---
description: Crée une nouvelle série fruit drama (concepts, bible.json, prompt de planche casting, arc de 4 parties) — usage : /serie <idée>
argument-hint: <idée ou « libre »>
---

Crée la série avec le skill **fruit-drama-showrunner** (lire d'abord sa section « Dans ce projet ») à
partir de l'idée : `$ARGUMENTS`.

1. Concepts (sauter si l'idée est déjà précise), puis bible → `fruit-drama/series/<slug>/bible.json`
   + `bible.md` lisible, prompt de planche casting.
2. Attendre la planche casting validée (`series/<slug>/casting.png`) avant tout plan.
3. Écrire `series/<slug>/da.json` (prompts seulement : style, palette, lumière, caméra, rythme,
   musique), puis les scripts des 4 parties (`series/<slug>/P<n>/script.md`) testés
   par le sous-agent critique.
4. Commit + push. Dernière ligne : « Prochaine étape : /ecris <slug> P1. »
