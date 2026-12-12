---
description: Propose 2 directions artistiques pour une série (image de test + extrait monté de 10 s), puis enregistre celle choisie dans da.json — usage : /da <histoire>
argument-hint: <histoire>
---

Direction artistique de la série `$ARGUMENTS` avec le skill **direction-artistique** (section
« Commande /da ») : 2 propositions dans `series/$ARGUMENTS/da/propositions/`, prompt Grok de
l'image de test de chacune (`montage/da.py --prompt-test`), extrait monté de 10 s de chacune
(`montage/extrait_da.py`), capture comparée, puis attendre le choix de l'utilisateur et écrire
`series/$ARGUMENTS/da.json`.
