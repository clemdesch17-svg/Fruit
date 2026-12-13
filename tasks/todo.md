# Todo — Contenu TikTok « fruits IA »

## Fait
- [x] Créer tasks/lessons.md et tasks/todo.md
- [x] Format : 1 histoire = 4 parties max, ~1 min par partie (scenarios/FORMAT.md)
- [x] Scénarios écrits : « La Banane Trahie », « Le Mariage de Pomme », 10 idées (scenarios/)
- [x] Moteur vidéo automatique (video/) : dessin + voix + musique + montage
- [x] « La Banane Trahie » parties 1 à 4 rendues (videos/banane_partie1..4.mp4, 50–54 s chacune)

## À faire
- [ ] Recevoir les skills / le TikTok de référence (le lien n'a pas pu être lu) et ajuster le style
- [ ] Mettre « Le Mariage de Pomme » en vidéo (nouveaux persos : Pomme, Poire, Raisin, Mamie Coco)
- [ ] Option : clé API d'un générateur vidéo IA (Kling, Veo, Runway…) pour un rendu hyper-réaliste

- [x] P3 (S01E03) monté : 52,3 s, 27 plans, QA PASSE, planches regardées, logos/néons sortis par zoom (2026-12-06)
- [ ] P4 (S01E04) « ∞ » : script + LISTE_PLANS écrits (12 clips) → tournage clip par clip, puis montage/QA/publish
- [x] Méthode V3 (image dédiée par clip) dans fd-shots, durée 60-90 s dans edit.py/qa.py/skills ; P4 P07-P12 réécrits + nouveau plan P10b

## [2026-12-11] LE PRESSOIR — EN PAUSE (décision de l'utilisateur : on change de série)
- P1, P2, P3 publiés/livrés. P4 arrêté : rushes P01-P06 gardés dans episodes/S01E04/rushes (non monté), prompts P07-P12 dans prompts/LISTE_PLANS.md.
- Prochaine étape : nouvelle série (mode de départ à choisir : 10 pitchs / une idée / format viral).

## [2026-12-11] NOUVELLE SÉRIE — LE MARI CACHÉ (series/le-mari-cache)
Base : doc « Le coco négligé » de l'utilisateur, MÉCANIQUE seulement (titre/secret/rebondissements/répliques originaux).
- [x] Bible (persos EN verrouillés, voix, décors, objets sans lettres, arc 4 parties)
- [x] P1 script (~66 s, 27 plans, 15 clips) → episodes/S01E01/script.md
- [x] P1 prompts V3 : 5 références R1-R5 + C01-C15 (image + vidéo 6 s) → episodes/S01E01/prompts/LISTE_PLANS.md
- [ ] Utilisateur : générer R1-R5 → je valide
- [ ] Clips C01-C15 (image validée puis vidéo) → rushes/
- [ ] Montage, QA, publish.md P1
- [ ] Scripts P2-P4

## [2026-12-11] SÉRIE OFFICIELLE = « LE COCO QU'ELLE A JETÉ » (doc utilisateur, remplace « Le mari caché »)
Dossier : series/le-mari-cache (bible.md pointe vers references/doc_utilisateur_le-coco-quelle-a-jete.txt)
- [x] Planche casting validée (references/planche_casting.png)
- [x] P1 « Le +1 » : 10 clips + 1 réaction option (C03b) → episodes/S01E01/prompts/LISTE_PLANS.md (générateur gen_p1_coco.py)
- [ ] Images C01-C10 validées puis vidéos 6 s → rushes/
- [ ] Montage P1 (incrustations : notification Pino, nom Pruneau, sous-titres, carte PARTIE 1), QA, publication
- [ ] Prompts P2-P4

- [x] 2026-12-11 — P1 « Le +1 » montée : final.mp4 75 s, QA OK (2 écarts assumés), publish.md prêt. Prochaine étape : prompts P2 « Le fondateur ».
- [ ] 2026-12-11 — P2 « Le fondateur » : 17 clips écrits (episodes/S01E02/prompts/LISTE_PLANS.md, générateur gen_p2_coco.py). En cours : C01 → l'utilisateur génère image puis vidéo, je vérifie chaque clip.

- [x] P2 « Le fondateur » montée : final.mp4 99 s, 17 plans, QA = mêmes KO acceptés que P1 + alerte durée (justifiée) ; publish.md prêt
- [x] P3 FINALE « Les 12 euros » montée (2026-12-12) : final.mp4 91,2 s, 20 plans, débruitage (fond -49 dB), « FIN », -15 LUFS ; QA : durée/format/temps morts/relance/ouverture/fin/saturation OK, KO acceptés = plans longs (règle 12-15 mots) + silence 1 s sous « FIN » ; planches regardées ; publish.md prêt

## Nouvelle série « Joue comme une patate » (2026-12-12) — fruit-drama/series/joue-comme-une-patate/
Doc utilisateur : https://claude.ai/artifact/CjC6nqo4xPFYDd1ViMVthN (4 parties). Choix utilisateur : planche gardée mais SANS logos (v2 à régénérer), voix Grok seule (pas d'ElevenLabs, pas de bruitages/musique), 1 perso parle par clip.
- [x] Planche casting v2 (swooshes restants acceptés par l'utilisateur)
- [x] P1 « Tu réussiras jamais » : 16 clips tournés et vérifiés (C16 gardé malgré « retard »→« redire », choix utilisateur)
- [x] P1 montage + QA + publish (final.mp4 86,9 s, publish.md) — à publier par l'utilisateur
- [x] P2 « Six mois » : 16 clips (S01E02/prompts/LISTE_PLANS.md) — tournage
- [x] P2 montage + QA + publish (final.mp4 90,4 s)
- [ ] P3 « Le Clasico » : 22 clips écrits (S01E03/prompts/LISTE_PLANS.md, DECOUPAGE.md) — tournage. DEMANDE UTILISATEUR = plus fluide, plus de plans, meilleure qualité → ~28-32 plans de 1,5-3 s (au lieu de 16 × 5,5 s), clips d'action muets coupés en 2-3 plans, contrechamps/réactions, enchaînement image de fin → image de départ, plans foot vitesse réelle, netteté au montage
- [ ] P4 (P3/P4 = scènes de match : 1 action par clip, ralentis, gros plans pied/ballon, clips d'action muets)

## Chaîne de montage automatique (brief utilisateur 2026-12-12)
- [x] 1. Arborescence + format decoupage.json validés par l'utilisateur (9 types, mot vert dans texte, L-cut libre, musique par dossier, flashback, Anton)
- [x] 2. monte_episode.py + test 5 clips factices (series/_test-montage/P1/export : captures, planche, rapport) + test MANQUANT
- [x] 3. controle_episode.py (fait en même temps : nécessaire pour le rapport du test) — ATTENDRE OK utilisateur pour 4-5
- [x] 4. Skills montage-episode + controle-episode + commande /monte (fruit-drama/.claude/)
- [x] 5. README montage/README.md
- [x] Vérifs sur vrai matériel : synchro whisper au mot (series/_test-reel, 3 captures) ; Real-ESRGAN refusé (1,7-5,1 s/image CPU → 1-3 h/partie)
- [ ] 6. Premier vrai montage : joue-comme-une-patate P3 (attend decoupage.json + clips + voix P3-V01..V24) — voix P3-V01.mp3 ElevenLabs pas encore reçue pour la vérif synchro

## Commande /range <histoire> P<n> (demande 2026-12-12)
- [x] montage/range_episode.py : inbox (zip décompressés) → decoupage.json + CSV voix + clips (ordre de date → ordre des id, versions v1/v2 détectées par 1re image, meilleure = mouvement + netteté) + voix option B (whisper vs CSV, < 80 % = à confirmer) ; ajustements --decaler / --echanger / --version / --voix ; planche de vérification ; liste des manquants
- [x] montage/voix_elevenlabs.py : option A, eleven_v3, voix fixe par perso (bible.json), --estimer (caractères) / --generer, timestamps ElevenLabs ; testé contre un faux serveur ; clé via formulaire sécurisé ou .env non commité
- [x] montage/sons_cc0.py : banques vides → previews Freesound CC0 + CREDITS
- [x] skill range-episode + commande /range ; README
- [x] Test : faux inbox (5 clips noms aléatoires, 3 voix, 1 zip) → planche de vérification montrée
- [x] Banques de sons remplies : 42 sons CC0 Freesound (assets/CREDITS_sons.csv)
- [ ] Clé ElevenLabs (formulaire sécurisé) + voice_id par personnage dans series/joue-comme-une-patate/bible.json → générer P3 (24 voix, 1 037 caractères)

## Voix Grok seulement (changement utilisateur 2026-12-12) — plus d'ElevenLabs
- [x] alignement.py : transcrire/apparier réutilisables, « taux » = mots exacts reconnus (chiffres → lettres, pluriels muets ignorés), mots non reconnus listés ; ElevenLabs retiré
- [x] range_episode.py : clips écoutés (whisper, cache) → ancrés sur le plan de leur réplique ou « clip voix » hors champ (quel que soit le nom) ; muets par date ; versions départagées par le taux ; voix.json ; bilan avec taux (🔴 < 85 %)
- [x] monte_episode.py : voix à l'écran = son entier du clip calé sur l'image (mesuré : 1 ms) + L-cut ; hors champ = voix nettoyée ; ambiance -12 dB sous la musique (mesuré -13 à -15 dB RMS) ; flashbacks muets
- [x] controle_episode.py : tableau des taux, 🔴 < 85 % avec mots en cause (cas rouge testé : P2-05 v1 84 %)
- [x] voix_elevenlabs.py, faux_elevenlabs.py, _test-range supprimés ; README, skills range/montage/controle, /range à jour
- [x] Test series/_test-grok/P2 (9 vrais clips Grok P2, noms aléatoires, 1 zip, 1 clip voix, 2 versions, 5 plans qui réutilisent un clip) : /range COMPLET, /monte OK, captures + réécoute whisper OK
- [x] Reprendre ensuite : skills showrunner/production-pack (voix Grok), /serie /ecris /refais (fait dans la section DA)

## Direction artistique par série (demande 2026-12-12)
- [x] montage/da.py : schéma da.json (image, etalonnage, camera, rythme, transitions, sous_titres, son, habillage, signature), défauts = grammaire de base, prompt d'image de test (--prompt-test)
- [x] /monte : étalonnage avant l'agrandissement, sous-titres (police, taille, couleurs, position, animation), musique et niveaux, carte de fin, sons signature, caméra interdite ; grammaire : transitions hors DA = erreur, rythme de la DA
- [x] /controle : rythme et éclairs selon la DA
- [x] montage/extrait_da.py : extrait de ~10 s monté sur de vrais clips de la série (réplique Grok native, insert zoom, éclair, flash, carte)
- [x] montage/verifie_decoupage.py : contrôle du découpage avant tournage (testé sur _test-grok P2 : erreurs attendues listées)
- [x] joue-comme-une-patate : bible.json, casting.png, da.json « foot dramatique » ; propositions A foot / B thriller froid : extraits rendus, comparaison regardée (saturation 175 vs 121, carte or « PARTIE 1 » vs rouge « ÉPISODE 1 », mot clé vert vs jaune)
- [x] skills : fruit-drama-production-pack et fruit-drama-showrunner (versions Grok de l'utilisateur + section « Dans ce projet » + Règle d'or 3), direction-artistique ; commandes /da /serie /ecris /refais ; README
- [ ] À confirmer par l'utilisateur : couleur or #FFD24A de « PARTIE N », battement de cœur avant les révélations
- [ ] /refais joue-comme-une-patate P2 — attendre la demande de l'utilisateur

## Simplification du montage (demande 2026-12-12) — clips dans l'ordre des prompts, image intacte
- [x] monte : plus d'étalonnage, de push-in, de zoom_punch, de ralenti, de filtre flashback ; chaque clip coupé à sa durée (0,3 s après le début, ou 0,15 s avant la réplique à l'écran) ; éclairs, sous-titres, musique, bruitages, carte de fin — mesuré : couleur moyenne montage = clip d'origine (écart < 1/255)
- [x] DA : n'agit au montage que sur les sous-titres et la carte ; etalonnage retiré du schéma et des da.json ; son / signature → écrits dans le découpage (sfx_signature_plan)
- [x] range : clips rangés dans l'ordre des prompts (date), clips voix compris ; whisper vérifie (test --desordre : alerte « ordre décalé ? », corrigée par --echanger)
- [x] prompts.md numéroté dans l'ordre de génération, clip voix après son plan ; 1 plan = 1 clip (verifie_decoupage refuse clip réutilisé, zoom_punch, vitesse, push_in)
- [x] extrait_da (son des rushes coupé hors réplique : whisper n'entend que la réplique), skills, README, commandes ; test _test-grok P2 range + monte OK

## Retour aux vidéos simples (demande 2026-12-12)
- [x] monte_episode.py réécrit (~480 → court) : clips dans l'ordre coupés à leur durée ; son des clips tel quel + L-cut (plan suivant -14 dB dessous) ; musique basse avec ducking (mesuré : -9 dB quand on parle) ; sous-titres fixes Anton blanc contour noir mot clé vert ; éclair + whoosh seulement au changement de decor (testé : 3 éclairs aux 3 changements) ; 0,3 s de noir + PARTIE N centrée + boom ; flashback N&B seulement si demandé ; alertes chevauchement / réplique coupée
- [x] supprimé : étalonnage, DA au montage, /da, extrait_da.py, grammaire.py, skill direction-artistique, propositions de DA, push-in, zoom, speed ramp, grain, vignette, flash blanc, bruitages auto, overlays, refus de grammaire
- [x] controle court : durée totale, plans manquants, voix mal reconnues (+ alertes du montage)
- [x] da.json = prompts seulement ; verifie_decoupage simplifié (decor obligatoire) ; skills, commandes, README
- [x] tests : _test-grok P2 (range + monte), _test-montage, _test-manquant
