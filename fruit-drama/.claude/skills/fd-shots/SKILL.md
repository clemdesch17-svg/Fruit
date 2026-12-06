---
name: fd-shots
description: Liste des plans et prompts image/vidéo d'un épisode fruit drama pour Grok Image et Grok Imagine — partition minutée (caméra + action + réplique + son par tranche de secondes, modèle : le combat de boxe Star/Pitaya), cadrages variés, ≥ 40 % de plans en mouvement, règles anti-bug Grok vérifiées, sortie shots.json + prompts/. À utiliser pour écrire ou corriger n'importe quel prompt d'image ou de vidéo.
---

# fd-shots — plans et prompts

## Format
Vertical **9:16, 1080×1920**. Prompts en **anglais**, répliques en **français**. Chaque prompt vidéo =
`[bloc STYLE] + CAMERA (par tranche) + [décor + palette + foule vivante] + [blocs canoniques des persos, gauche → droite] + stickers lisibles + ACTION (par tranche) + [sécurité anime si action] + [répliques → fd-voice] + émotion + ends mid-action + Sound (par tranche) + No subtitles, no music.`

## La « partition minutée » (méthode de référence)
Modèle : plan 9 de la P1 du Pressoir (combat de boxe Star/Pitaya, `series/le-pressoir/grok-partie-1.md`).
1. Le temps est découpé en tranches : 6 s → 0-2 / 2-4 / 4-6 ; 10 s → 0-3 / 3-6 / 6-8 / 8-10.
2. Chaque tranche = **une action ET la réponse de l'autre** (attaque + esquive ; réplique + réaction ; geste + regard).
3. **La caméra change à chaque tranche** → chaque clip donne 2-4 plans de 1-2,5 s au montage.
4. Répliques accrochées aux gestes ; son placé par tranche ; le décor participe.
5. `starts at the very first frame, they never pose` … `ends mid-action, no ending pose`.

## Méthode V3 « une image dédiée par clip » (depuis P4 — c'est ce qui rend les vidéos propres)
Constat P1-P4 : les erreurs venaient surtout de clips lancés depuis une image générique (perso en pied, autre pose) → Grok recompose, invente des cadrages, du texte, des logos, perd des répliques.
1. **Pour chaque clip, d'abord une image de départ dédiée** (Grok Image, références jointes et **numérotées** `image1 = …`) qui est **exactement la 1re frame** : cadrage, poses, expressions, lumière, place de chacun. Cadrer **au-dessus des genoux** (pas de baskets → pas de logo) sauf besoin. Fond : foule en bokeh, écrans à formes abstraites, **aucune lettre**.
2. L'utilisateur m'envoie l'image → je la vérifie (persos, stickers, texte, logos) **avant** l'animation.
3. Prompt vidéo **simple** : `The first frame is exactly the start image`, **un seul mouvement de caméra**, **une action** claire, **1 à 2 répliques max (8-12 mots en 6 s)**, son. Plus de découpage caméra 0-2/2-4/4-6 dans un clip de 6 s (Grok fait des coupes et des morphings).
4. Combat 10 s : 3 temps max, une seule caméra (épaule qui tourne OU ralenti), pas de vue du dessus + gros plan dans le même clip.
5. Plus de clips plutôt que des clips chargés : 15-20 clips pour 60-90 s.

## Cadrages et mouvement
- Par plan : cadrage (gros plan, plan moyen, large, contre-plongée, plongée, de dos) + mouvement (push-in, travelling, caméra portée, whip pan, orbite) + **une action unique** + durée cible (1-2,5 s).
- Jamais 2 plans de suite avec le même cadrage. **≥ 40 % de plans en mouvement**. Gros plan visage sur chaque réplique importante.
- Combat : boxe + magie anime (garde, slip/duck/weave, coups chargés de pouvoir, ondes de choc), caméra ras du sol → épaule qui tourne + ralenti → travelling → très gros plan cri.

## Règles anti-bug Grok (toutes vérifiées sur des clips ratés)
1. Tout perso qui agit est **dans l'image de départ** (sinon Grok l'invente).
2. Tout **objet clé** est déjà visible dans l'image de départ ; la caméra ne « va jamais chercher » un objet absent (→ coupe floue + morphing).
3. Objet porté/tenu : `stays exactly the same the whole time, flat, never turns, never opens` + `nobody lets go, nobody walks away, only faces and arms act`.
4. Action = **solo ou duo** ; groupes de 3-4 seulement pour parler/réagir.
5. **Personne ne regarde la caméra** ; persos de trois quarts ; `the camera stays at the same height`, pas de pull-back sur une action.
6. Persos grands au départ ; `the same two characters the whole time, all visible in every frame`.
7. K.O. dans un plan de coupe séparé. Pas d'ENCHAÎNE depuis une image où un visage est caché.
8. Durée Grok : choisir **6 s** pour un dialogue (en 10 s Grok invente des fins muettes ou des dérives), 10 s pour un combat.

## Cohérence
- Image clé de chaque plan d'abord (Grok Image + références de la bible), puis image-to-video dans Grok Imagine. Mêmes références pour un même perso.
- **Image à plusieurs persos (Grok Image)** : joindre une référence par perso et les **numéroter** dans le prompt : `image1 = FIGO (sticker "∞"), image2 = KING DURIAN, image3 = PITAYA…` + `This scene belongs to the same story as the previous references and scenes.` Préciser l'**état** du perso si besoin (`image1 = COCO (sticker gris)`).
- Bloc canonique du perso collé mot pour mot ; numéros sur le front rappelés : `Forehead stickers stay clearly readable: …`.

## Volume et variantes (épisode ~1 min)
- **25 à 35 plans** au montage. Un clip Grok de 6-10 s n'est gardé que sur son meilleur passage de 1-2,5 s (ou 2-3 passages s'il change de cadrage) → demander des clips avec **une action claire au milieu**, pas au tout début ni à la fin (les clips IA démarrent et finissent souvent figés).
- **Plans clés (hook, relance, climax, cliffhanger) : 2 variantes** (`P01.mp4` + `P01b.mp4`), même prompt, autre essai ou autre cadrage.
- Outil : Grok Imagine / Grok Image (utilisé par l'utilisateur) ; les mêmes prompts anglais fonctionnent dans Veo / Nano Banana (abonnement Gemini).

## Sortie
- `episodes/S01E0N/prompts/LISTE_PLANS.md` (liste de tournage pour l'utilisateur) : par plan → numéro, rôle (hook/relance…), image de départ à utiliser, **prompt à copier**, durée Grok (6 ou 10 s), **nom de fichier attendu** (`P01.mp4`, `P02.mp4`, `P02b.mp4`…) à déposer dans `episodes/S01E0N/rushes/`.
- `episodes/S01E0N/shots.json` : `{"accroche": "...", "plans": [{"id", "clip", "debut", "fin", "persos", "repliques": [{"perso", "texte"}], "prompt_image", "prompt_video", "son", "duree_cible"}]}` (`clip`/`debut`/`fin` remplis une fois le clip validé ; lu par `fd-edit`).
- `episodes/S01E0N/prompts/planNN.md` prêts à copier.

## Exemples
- ✅ `CAMERA 0-2s: low angle close-up, fast push-in… ACTION 0-2s: Durian flicks the potato's forehead… 2-4s: the potato flies across the arena…` (une action par tranche, caméra qui change).
- ❌ `Figo stands in the arena, looking at the camera, then the camera slowly zooms out to reveal the crates` (pose, regard caméra, objets absents de l'image de départ).

## Checklist
- [ ] Partition minutée par tranche · caméra différente à chaque tranche
- [ ] Persos et objets clés dans l'image de départ · solo/duo pour l'action
- [ ] Personne face caméra · commence dès la 1re image · finit en mouvement
- [ ] Sans le son, on comprend qui fait quoi
- [ ] 25-35 plans prévus · 2 variantes pour hook/relance/climax/cliffhanger · noms de fichiers dans LISTE_PLANS.md
