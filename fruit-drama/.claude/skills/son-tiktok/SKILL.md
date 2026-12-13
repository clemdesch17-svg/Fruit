---
name: son-tiktok
description: Son d'un épisode TikTok fruit drama monté avec tools/ — zéro silence, J/L-cuts, voix égalisées, lit sonore continu (ambiance + musique duckée sous les voix), bruitages et whoosh, −14 LUFS true peak ≤ −1. Script tools/sound.py. À utiliser pour régler ou vérifier le mix, ou quand la QA signale des silences ou une mauvaise loudness.
---

# son-tiktok — le son ne s'arrête jamais

## Règles
1. **Zéro silence numérique** : max 0,15 s entre deux répliques (edl.py vise 0,10 s). QA : 0 silence > 0,25 s à −35 dB.
2. **J-cut / L-cut systématiques** sur les dialogues : la voix suivante démarre 0,2 s avant la coupe image (J), ou la voix déborde 0,2 s sur le plan suivant (L). Alternés par edl.py.
3. **Lit sonore continu** sous toute la vidéo : ambiance du lieu + musique tension/émotion, **ducking** : musique −28 dBFS entre les répliques, −40 dBFS sous la voix (≈ 22 dB sous une voix à −18 dBFS), attaque 80 ms, relâche 300 ms. Enveloppe calculée depuis les mots (pas de sidechain approximatif).
4. **Bruitages** sur chaque impact, chute, porte, pas ; **whoosh discret** seulement sur les coupes d'action (−26 dB).
5. **Voix égalisées** d'un clip à l'autre (RMS de parole → −18 dBFS, ±10 dB max), fondu 15 ms à chaque coupe audio (pas de clic).
6. **Loudness finale −14 LUFS, true peak ≤ −1 dB** (loudnorm 2 passes, visée −1,5 avant AAC).
7. Grok ajoute un bourdonnement sous les voix ? `"debruiter": true` dans serie.json (noisereduce, profil = passage le plus calme du clip), puis relancer probe.

## Fichiers
- `assets/music/` : musiques libres de droits (wav/mp3). serie.json `"musique": "tension"` = 1er fichier dont le nom commence par « tension ».
- `assets/ambiances/` : stade, vestiaire, rue, pluie… serie.json `"ambiance": "stade"`.
- `assets/sfx/` : nommés par type : `whoosh_1.wav`, `impact_poing.wav`, `porte.wav`, `pas.wav`, `chute.wav`. L'EDL (`sfx[].type`) prend le 1er fichier dont le nom commence par le type.
- Aucun son n'est synthétisé par code : sans fichier, sound.py l'écrit dans le rapport (« ⚠ pas de musique ») et la QA échouera probablement sur les silences.
- Réglages fins : serie.json `"regles": {"musique_entre": -28, "musique_sous_voix": -40, "ambiance": -36, "sfx": -16, "whoosh": -26}`.

## Commandes
```bash
python3 tools/sound.py episodes/<ep>          # → work/mix.wav (+ work/son.json : notes, mesures)
python3 tools/run.py episodes/<ep> --depuis sound
ffmpeg -i out/final.mp4 -af silencedetect=n=-35dB:d=0.25 -vn -f null -      # silences
ffmpeg -i out/final.mp4 -af loudnorm=print_format=summary -f null -         # loudness
```
