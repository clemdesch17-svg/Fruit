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
- Bloc canonique du perso collé mot pour mot ; numéros sur le front rappelés : `Forehead stickers stay clearly readable: …`.

## Sortie
- `episodes/S01E0N/shots.json` : `{"accroche": "...", "plans": [{"id", "clip", "debut", "fin", "persos", "repliques": [{"perso", "texte"}], "prompt_image", "prompt_video", "son", "duree_cible"}]}` (`clip`/`debut`/`fin` remplis une fois le clip validé ; lu par `fd-edit`).
- `episodes/S01E0N/prompts/planNN.md` prêts à copier.

## Checklist
- [ ] Partition minutée par tranche · caméra différente à chaque tranche
- [ ] Persos et objets clés dans l'image de départ · solo/duo pour l'action
- [ ] Personne face caméra · commence dès la 1re image · finit en mouvement
- [ ] Sans le son, on comprend qui fait quoi
