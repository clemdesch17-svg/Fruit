# JOUE COMME UNE PATATE — Partie 1 « Tu réussiras jamais » (d'après le doc de l'utilisateur)
# Ton : méchant, insultes et grossièretés voulues par l'utilisateur, pas de jeux de mots sur « patate ».
# Règles : 1 seul perso parle par clip, réplique de 10-15 mots, voix Grok seule (pas de bruitages/musique), aucun logo, aucun texte lisible.
STYLE="modern Pixar 3D movie look, ultra detailed, warm golden-hour sunlight with glowing rim light, rich saturated warm colors, deep shadows and depth, detailed lived-in background, glossy realistic skin textures, big expressive eyes, crisp sharp focus, high resolution, not anime, not flat, not washed-out, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality, the same face, hair, skin and outfit as on the sheet"
NOLOGO="This is a fictional club: all clothes, boots and walls are plain, with no real club crest, no emblem, no badge, no logos, no brand marks, no swoosh, no numbers, no letters anywhere."
C={"PATO_BEFORE":"skinny 17-year-old potato boy with golden-brown potato skin and freckles, messy dark brown hair, a small green sprout on top of his head, big brown eyes, faded red and blue striped football jersey, black shorts, mismatched red and blue socks, worn muddy football boots",
"PATO_AFTER":"athletic 17-year-old potato boy with golden-brown potato skin and freckles, short brown undercut hair, a small green sprout on top of his head, confident eyes, red and blue striped football kit, white wristband, navy socks with red bands, black football boots",
"GOLDEN":"17-year-old golden apple boy with smooth golden-yellow apple skin, swept blond hair, a small green leaf on top of his head, blue eyes, cocky smile, white and gold football kit, thin gold chain, white socks with gold bands, gold football boots",
"MR_GOLDEN":"55-year-old red apple man with a big shiny red apple-skin face, slicked silver-grey hair, a small brown apple stem on top of his head, thick black eyebrows, stern cold look, cream-white suit, gold paisley scarf, gold rings, gold watch, gold shoes",
"MAMAN":"45-year-old potato woman with golden-brown potato skin and freckles, brown hair in a bun with a small green sprout, warm brown eyes, kind tired smile, grey cleaning uniform dress with a white apron, white sneakers, a plain blue and red knitted scarf",
"CELERI":"65-year-old celery man with pale green celery skin, celery leaves sprouting from the top of his head, short white hair, grey stubble, hard eyes, navy tracksuit with red side stripes, a silver stopwatch on a chain around his neck, white sneakers, nothing in his mouth"}
POS={"PATO_BEFORE":"PATO BEFORE, the 1st from the left","PATO_AFTER":"PATO AFTER, the 2nd from the left","GOLDEN":"GOLDEN, the 3rd from the left","MR_GOLDEN":"MR GOLDEN, the 4th from the left","MAMAN":"MAMAN PATATE, the 5th from the left","CELERI":"COACH CELERI, the 6th from the left"}
NOM={"PATO_BEFORE":("Pato","his"),"PATO_AFTER":("Pato","his"),"GOLDEN":("Golden","his"),"MR_GOLDEN":("Mr Golden","his"),"MAMAN":("Maman Patate","her"),"CELERI":("Coach Celeri","his")}
QUI={"PATO":"the skinny potato boy","GOLDEN":"the golden apple boy in the white and gold kit","MR_GOLDEN":"the big red apple man in the cream-white suit","MAMAN":"the potato woman in the grey cleaning uniform","CELERI":"the old celery man in the navy tracksuit"}
VS={"PATO":"young 17-year-old boy, clear, determined","GOLDEN":"young 17-year-old boy, bright, clear, mocking","MR_GOLDEN":"deep, rich, contemptuous man of 55","MAMAN":"soft, warm, tired woman of 45","CELERI":"raspy, slow, old man of 65"}
TERRAIN="a youth football pitch in the city at golden hour, warm low sun and lens flare, bright green grass with muddy patches, a white goal with a plain net, apartment buildings and tall floodlights blurred behind, no advertising boards"
TRIBUNE="a small stand next to the same city football pitch at golden hour, warm low sun, blurred colorful parents sitting behind, apartment buildings in the background"
VESTIAIRE="an old changing room of a fictional neighborhood club, warm golden sunlight coming through a high window, wooden benches, plain red and blue painted walls with nothing on them, empty metal hooks, no jerseys on the walls, no flags, no banners, no frames, no crests, no papers, no posters"
PARKING="a city parking lot at night in the rain, one warm orange streetlight, glowing wet reflections on the ground, an old concrete wall, apartment windows lit far behind, cinematic contrast"
NOTXT="No text, no letters, no numbers, no logos, no signs, no banners, no watermark anywhere in the image."
# (id, titre, persos à l'image, décor, cadrage image, caméra, action, (qui parle, réplique, jeu) ou None = plan muet)
clips=[
("C01","HOOK — Golden se moque",["GOLDEN","PATO_BEFORE"],TERRAIN,
 "medium shot: Golden standing with one foot on the ball, laughing at Pato who lies in the mud behind him, Golden's lips slightly parted; Pato looks sad and humiliated, eyes full of tears, eyebrows raised in pain, never smiling, mouth closed.",
 "a quick push-in on Golden","Golden laughs and points down at Pato with one hand at chest height; Pato stays in the mud.",
 ("GOLDEN","Regardez-moi ce bouffon par terre. T'es vraiment le joueur le plus nul du terrain.","mocking, laughing, loud and clear")),
("C02","Golden : t'es fait pour la boue",["GOLDEN","PATO_BEFORE"],TERRAIN,
 "medium close-up: Golden looking down with contempt, the ball under his foot, Pato getting up on his knees behind him, his face covered in mud, sad and humiliated, never smiling, mouth closed; Golden's lips slightly parted.",
 "a slow push-in on Golden's face","Golden looks down at Pato with contempt, his foot on the ball; Pato keeps his mouth closed.",
 ("GOLDEN","Relève-toi, minable. Ici, c'est du foot, pas un club pour les ratés comme toi.","contemptuous, cold, loud and clear")),
("C03","M. Golden : la chose qui tombe",["MR_GOLDEN","MAMAN"],TRIBUNE,
 "medium shot: Mr Golden sitting in the stand, turning to Maman Patate sitting next to him, smug, lips slightly parted; Maman Patate looks at the pitch, worried, no smile, mouth closed.",
 "a slow push-in on Mr Golden","Mr Golden turns to her with a smug smile; Maman Patate keeps her mouth closed.",
 ("MR_GOLDEN","C'est votre fils, ce truc qui se roule par terre ? Quelle honte, franchement.","disdainful, slow, loud and clear")),
("C04","Maman : il s'appelle Pato",["MAMAN","MR_GOLDEN"],TRIBUNE,
 "close-up of Maman Patate turning to Mr Golden, hurt but proud, her scarf held at her chest, lips slightly parted; Mr Golden blurred next to her, mouth closed.",
 "a slow push-in on her face","Maman Patate looks at him, hurt but proud, hands on her scarf at chest level; Mr Golden keeps his mouth closed.",
 ("MAMAN","Il s'appelle Pato. Et lui, il a pas besoin de son papa pour jouer.","hurt, proud, loud and clear")),
("C05","M. Golden : il réussira jamais",["MR_GOLDEN","MAMAN"],TRIBUNE,
 "medium shot: Mr Golden standing up in the stand, one hand open towards the pitch at chest height, cruel smile, lips slightly parted; Maman Patate sitting below him, mouth closed.",
 "a low-angle slow push-in on Mr Golden","Mr Golden speaks to the whole stand, one open hand towards the pitch; Maman Patate keeps her mouth closed.",
 ("MR_GOLDEN","Votre fils est un déchet, madame. Il réussira jamais dans le foot. Jamais.","loud, cruel, slow, loud and clear")),
("C06","Maman se lève",["MAMAN","MR_GOLDEN"],TRIBUNE,
 "medium close-up: Maman Patate standing up, her scarf pressed against her chest with both hands, eyes shining, firm, lips slightly parted; Mr Golden blurred, mouth closed.",
 "a slow push-in on her face","Maman Patate stands firm, scarf pressed to her chest; Mr Golden keeps his mouth closed.",
 ("MAMAN","Vous êtes un homme méchant et tout petit. Mon fils a plus de cœur que vous.","trembling, firm, loud and clear")),
("C07","M. Golden : du ménage demain",["MR_GOLDEN","MAMAN"],TRIBUNE,
 "close-up of Mr Golden, bored and cold, not even looking at her, lips slightly parted; Maman Patate blurred, mouth closed.",
 "a slow push-in on his face","Mr Golden looks away from her, bored and cold; Maman Patate keeps her mouth closed.",
 ("MR_GOLDEN","Ferme-la, la bonniche. Demain, sept heures, chez moi. Et tu nettoies mes chiottes.","bored, cold, loud and clear")),
("C08","Pato non retenu",["PATO_BEFORE"],VESTIAIRE,
 "medium close-up: Pato sitting alone on a wooden bench, muddy, holding his old ball on his knees, eyes full of tears, lips slightly parted.",
 "a slow push-in on his face","Pato sits still, the ball on his knees, eyes full of tears.",
 ("PATO","Non retenu... Six ans à me tuer à l'entraînement, et ils m'ont jeté comme un déchet.","broken, sad, loud and clear")),
("C09","Golden : même ton club",["GOLDEN","PATO_BEFORE"],VESTIAIRE,
 "medium shot: Golden standing behind Pato who sits on the bench holding his old ball, hands on his hips, cruel nasty sneer, eyebrows lowered, lips slightly parted; Pato looks at the floor, eyes full of tears, mouth closed.",
 "a slow push-in on Golden","Golden sneers down at Pato with cruel eyes, hands on his hips, never a kind smile; Pato keeps his eyes on the floor, mouth closed.",
 ("GOLDEN","Même ton club veut plus de toi, sale raté. Dégage de mon vestiaire.","mocking, cruel, loud and clear")),
("C10","Golden : ta mère a mes sols à laver",["GOLDEN","PATO_BEFORE"],VESTIAIRE,
 "close-up: Golden leaning down next to Pato's head, cruel smile, lips slightly parted; Pato's face frozen, mouth closed.",
 "a slow push-in on Golden's face","Golden leans down near Pato's head, cruel smile, his hands behind his back; Pato keeps his mouth closed.",
 ("GOLDEN","Et dis à ta mère de bien frotter mes chiottes demain. C'est son métier, non ?","cruel, mocking, loud and clear")),
("C11","Les larmes deviennent de la rage",["PATO_BEFORE"],VESTIAIRE,
 "extreme close-up of Pato's face, tears in his eyes, jaw clenched, mouth closed.",
 "a very slow push-in on his eyes","Pato's sad eyes slowly turn into pure rage, mouth closed, he says nothing.",
 None),
("C12","Parking, la nuit, sous la pluie",["PATO_BEFORE"],PARKING,
 "medium shot: Pato soaked by the rain, standing in front of the concrete wall, the ball at his feet, out of breath, angry, lips slightly parted, his face lit by the streetlight.",
 "a slow push-in on his face","Pato stands still in the rain, out of breath, the ball at his feet.",
 ("PATO","Jamais ? Ils ont dit jamais ? Je vais tous leur faire fermer leur gueule.","angry, out of breath, loud and clear")),
("C13","Céleri sous le lampadaire",["CELERI","PATO_BEFORE"],PARKING,
 "medium shot: Coach Celeri standing under the streetlight in the rain, arms crossed, hard look, lips slightly parted; Pato blurred in the foreground, soaked, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri stands still, arms crossed, in the rain; Pato keeps his mouth closed.",
 ("CELERI","T'as aucun talent, gamin. Je te regarde depuis une heure. T'es nul à chier.","dry, raspy, slow, loud and clear")),
("C14","Pato : je sais",["PATO_BEFORE","CELERI"],PARKING,
 "close-up of Pato facing the coach, soaked, rain on his face, determined, lips slightly parted; Coach Celeri blurred, mouth closed.",
 "a slow push-in on Pato's face","Pato stands straight in the rain, determined; Coach Celeri keeps his mouth closed.",
 ("PATO","Je sais que je suis nul. Mais je lâcherai jamais. Même si je crève sur ce parking.","determined, loud and clear")),
("C15","Céleri : la rage, ça s'entraîne",["CELERI","PATO_BEFORE"],PARKING,
 "close-up of Coach Celeri, a tiny hint of respect in his hard eyes, lips slightly parted; Pato blurred, mouth closed.",
 "a slow push-in on his face","Coach Celeri looks at Pato, a tiny hint of respect; Pato keeps his mouth closed.",
 ("CELERI","Nul à chier... mais t'as la rage. Et la rage, ça se travaille, gamin.","intense, slow, raspy, loud and clear")),
("C16","Céleri : demain, cinq heures",["CELERI","PATO_BEFORE"],PARKING,
 "medium shot: Coach Celeri holding out his silver stopwatch at chest height towards Pato, hard look, lips slightly parted; Pato blurred, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri holds out the stopwatch at chest height, far from his mouth; Pato keeps his mouth closed.",
 ("CELERI","Demain, cinq heures du matin, au vieux stade. Une minute de retard, et tu dégages.","dry, firm, raspy, loud and clear")),
]
o=[]; w=o.append
w("# JOUE COMME UNE PATATE — Partie 1 « Tu réussiras jamais » — prompts Grok\n")
w("**Joins à chaque image :** la planche casting (image1) + references/ref_style_visuel.png (image2, style seulement). Image → tu me l'envoies → vidéo Grok Imagine 6 s. Voix seule, un seul perso parle par clip.\n")
for cid,label,refs,dec,shot,cam,action,dia in clips:
    use=", ".join(POS[k] for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    w(f"## {cid} — {label}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (six characters in a row). image2 = STYLE REFERENCE ONLY: copy its lighting, colors and rendering look, never its character, clothes or room. Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet. This scene belongs to the same story as the previous scenes. {STYLE}. {chars} {NOLOGO} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    if dia is None:
        w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame character, no morphing, nobody looks at the camera.\nAction: {action}\nNobody speaks. Total silence: no voice, no music, no sound effects. No subtitles, no text.\n```\n"); continue
    k,l,dl=dia
    K=k.replace('_',' ')
    others=[r for r in refs if not r.startswith(k)]
    shut=" ".join(f"{NOM[r][0]} keeps {NOM[r][1]} mouth closed." for r in others)
    poss="her" if k=="MAMAN" else "his"
    mouth=f" {K} speaks out loud on screen (not a voice-over, not a thought): {poss} mouth opens wide and closes on every syllable, perfectly lip-synced, {poss} mouth stays visible in frame the whole time, nothing in front of {poss} mouth."
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}, {poss} mouth always in frame. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\nOnly {K} speaks ({QUI[k]}). {shut}\n{K}'s voice: {VS[k]}, {dl}, pronounces every word distinctly, the sentence lasts about 5 seconds.{mouth}\nAt the very first frame, {K} says once, in French: \"{l}\"\nThen silence, mouth closed, until the end. No other words.\nSound: voice only, recorded dry in a silent studio. Total silence behind the voice: no music, no hum, no drone, no room tone, no ambience, no sound effects. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
print(len(clips),"clips")
