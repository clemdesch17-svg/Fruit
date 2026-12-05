---
name: fd-series-bible
description: Créer ou charger l'univers et les personnages d'une série fruit drama — concept en une phrase, règles du monde, palette, fiches persos avec 3 marqueurs visuels fixes, couleur dominante, voix verrouillée et bloc canonique à coller tel quel dans chaque prompt, images de référence. À utiliser avant tout script ou prompt d'une série, ou pour ajouter un personnage.
---

# fd-series-bible — univers et personnages

## Où
- Séries existantes : `series/<serie>/bible.md` (+ bloc YAML `# fruitpipe:bible` lu par le pipeline) et `series/<serie>/images-reference.md`.
- Nouvelle série (ou refonte) : `series/<serie>/bible/univers.md`, `bible/persos/<nom>.md`, `bible/refs/<nom>_front.png | _profile.png | _closeup.png`.

## univers.md
- **Concept en 1 phrase** (ex. « Dans l'Arène du Pressoir, les fruits les plus faibles finissent en jus. Une figue classée n°5 va défier le n°99. »).
- Règles du monde (3-5 lignes), ton, **palette fixe par décor** (EN, copiée dans chaque prompt), bloc `STYLE` commun.
- Ancrage culturel français : décors reconnaissables (rue parisienne, cité, kebab, métro, stade, plage du Sud), références **génériques** — aucun logo réel, aucune vraie personne.

## Fiche personnage `bible/persos/<nom>.md`
- Nom court, 1-2 syllabes (Fig, Duro, Kaï).
- Fruit + **3 marqueurs visuels fixes** (ex. figue violette · sweat noir à capuche · tatouages de vigne violets · « 5 » sur le front).
- Tenue fixe, silhouette, **couleur dominante unique** (reconnaissable en 0,3 s).
- Personnalité en 3 mots, manière de parler, tic verbal.
- **Voix verrouillée** (EN, 6 éléments : âge/genre, hauteur, grain, débit, accent, tic sonore) — voir `fd-voice`.
- **Bloc canonique** (EN) : la description visuelle complète, à coller **mot pour mot** dans chaque prompt où le perso apparaît, avec son étiquette/numéro.
- Images de référence : à générer dans Grok Image (fond neutre puis dans le décor), vérifier les 3 marqueurs.

## Règles
- **Jamais** de description libre d'un perso dans un prompt : toujours son bloc canonique.
- Images de référence **verticales 9:16**, persos en pied, grands, de gauche à droite comme dans le prompt ; seulement les persos du plan (solo `S_`, paire `P_`, groupe `G_`).
- Un objet clé d'une scène (porte, cageot, téléphone) doit être **dans l'image de référence** du plan.
- Pour Le Pressoir : héros **Figo** (figue « 5 », vrai niveau ∞), antagoniste **Roi Durian** (« 99 ») ; Piment = commentateur (apparitions ≤ 1-2 s) ; Pitaya, Grenad, Coco, Star = secondaires introduits progressivement.

## Exemples
- ✅ Bloc canonique Figo (EN), collé mot pour mot : « Figo is a young fig man with an athletic human body and a deep purple fig head… a slightly crooked white supermarket fruit sticker that reads "5". »
- ❌ « a purple fruit guy in a hoodie » (description libre → Grok change le design à chaque plan).

## Checklist
- [ ] Concept en 1 phrase compréhensible par un inconnu
- [ ] Chaque perso : 3 marqueurs, couleur unique, voix verrouillée, bloc canonique
- [ ] Références 9:16 vérifiées (marqueurs visibles, numéros lisibles)
