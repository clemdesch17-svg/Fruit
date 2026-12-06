---
name: fd-voice
description: Voix et dialogues des épisodes fruit drama dans Grok Imagine — voix verrouillée par personnage, répliques courtes en français parlé, direction de jeu « humaine » anti-voix robotique, rythme sans blancs, mixage (-14 LUFS, musique 10-15 dB sous les voix). À utiliser pour écrire ou corriger une réplique, une ligne de voix ou le mix.
---

# fd-voice — voix et dialogues

## Voix verrouillée (une par perso, dans la bible)
6 éléments en anglais, tous différents d'un perso à l'autre : **âge/genre** (levier n°1), **hauteur**, **grain**, **débit**, **accent/registre**, **tic sonore**. Copiée **mot pour mot** dans chaque prompt + `(very different from the other characters)`.
Le Pressoir (verrouillées) — Figo : `young man in his early twenties, low husky voice, speaks slowly and quietly in very short sentences, a short tired sigh before he talks, quiet confidence` · Durian : `middle-aged man, booming deep bass voice, gravelly and rough, slow heavy words, a low cruel chuckle between sentences` · Piment : `middle-aged man, very loud excited high tenor announcer voice, rolls his R's, stretches the words, screams like a wrestling commentator` · autres : voir `series/le-pressoir/bible.md`.

## Écrire
- **3 à 8 mots** par réplique, 6-8 répliques par épisode, citables.
- Français parlé : « t'es », « j'sais pas », pas de « ne », interjections (« Hein ? », « Pff »), phrases coupées.
- Chaque réplique **rebondit** sur la précédente (reprise d'un mot, question, contradiction).
- Le Pressoir : aucun gros mot.

## Dans le prompt Grok
- Chaque réplique **accrochée à un geste / un moment** : `at the very start`, `on her fire hook`, `at the end, looking away` ; écrire la réaction de celui qui écoute.
- Après les répliques : `All in French. Real human voice acting like a French-dubbed animated movie: natural breathing, little hesitations, real emotion, changing pitch and rhythm, never flat, never robotic, not text-to-speech. Only these lines of dialogue, no other words.`
- Volume : **6 s = 8-12 mots** (au-delà : blanc au début puis réplique coupée, vu en P2) ; 10 s = 15-20 mots ; combat = 2-3 cris courts, placés avant 8 s.
- **Qui parle** : nommer le locuteur par sa **position + un signe visible** (`Figo, on the left, the one in the black hoodie`), surtout quand 2 persos se ressemblent ou sont nombreux — Grok attribue la voix à ce qu'il voit.
- Voix hors champ : `off-screen through the arena loudspeakers, echoing`. Chiffres en toutes lettres. Éviter les mots que Grok prononce mal (« cageots » → « cajaux »).
- Personne ne parle à la caméra.

## Rythme et mix (montage)
- Pas de blanc > 0,4 s entre deux répliques (sauf silence dramatique voulu) : le montage coupe 0,25 s après le dernier mot.
- Voix autour de -14 LUFS (loudnorm), musique 10-15 dB sous les voix, effets (impacts, whoosh, foule) bien présents.
- Musique (option `series/<serie>/musique.mp3`) : tension/trap/orchestral, montée vers le climax, coupe sèche au cliffhanger. Sinon musique ajoutée dans TikTok.
- 2 prises si une voix sonne plate : garder la plus expressive.

## Exemples
- ✅ Figo : « …Salut. » (soupir avant, voix basse, presque rien) — la retenue fait le personnage.
- ❌ « Bonjour, je m'appelle Figo et je suis niveau cinq. » (exposition, voix plate).

## Checklist
- [ ] Lu à voix haute, ça sonne comme une vraie conversation
- [ ] Voix verrouillée copiée + direction humaine + « Only these lines »
- [ ] 3-8 mots par réplique, volume adapté à la durée du clip
