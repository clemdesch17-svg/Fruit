# JOUE COMME UNE PATATE — Partie 2 « Six mois » (d'après le doc de l'utilisateur)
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
VS={"PATO":"young 17-year-old boy, clear, determined","GOLDEN":"young 17-year-old boy, bright, clear, mocking","MR_GOLDEN":"deep, rich, contemptuous man of 55","MAMAN":"soft, warm, tired woman of 45","CELERI":"raspy, firm old man of 65"}
TERRAIN="a youth football pitch in the city at golden hour, warm low sun and lens flare, bright green grass with muddy patches, a white goal with a plain net, apartment buildings and tall floodlights blurred behind, no advertising boards"
TRIBUNE="a small stand next to the same city football pitch at golden hour, warm low sun, blurred colorful parents sitting behind, apartment buildings in the background"
VESTIAIRE="an old changing room of a fictional neighborhood club, warm golden sunlight coming through a high window, wooden benches, plain red and blue painted walls with nothing on them, empty metal hooks, no jerseys on the walls, no flags, no banners, no frames, no crests, no papers, no posters"
PARKING="a city parking lot at night in the rain, one warm orange streetlight, glowing wet reflections on the ground, an old concrete wall, apartment windows lit far behind, cinematic contrast"
NOTXT="No text, no letters, no numbers, no logos, no signs, no banners, no watermark anywhere in the image."
# (id, titre, persos à l'image, décor, cadrage image, caméra, action, (qui parle, réplique, jeu) ou None = plan muet)
STYLE_NUIT=STYLE.replace("warm golden-hour sunlight with glowing rim light","warm glowing lamp light with a glowing rim light, deep blue night tones")
VIEUX_STADE="an old neighborhood football stadium just before dawn, deep blue sky with the first orange glow on the horizon, one warm floodlight on, worn concrete stands and stairs, old wooden benches, worn grass, no advertising boards"
ESCALIERS="the long worn concrete stairs of the same old stadium stands just before dawn, deep blue sky with an orange glow on the horizon, one warm floodlight, puddles"
VESTIAIRE_REAL="a luxurious changing room of a rich fictional club, white marble and gold, warm golden light from ceiling lamps, white leather seats, plain walls with nothing on them, no jerseys on the walls, no flags, no banners, no crests"
CHAMBRE="a tiny modest bedroom at night, one warm bedside lamp, an old single bed, a worn football in the corner, plain walls with nothing on them, no posters"
PALAIS="a huge modern stadium pitch at golden hour, golden confetti in the air, warm low sun and lens flare, blurred crowd in the stands, no advertising boards"
PLUIE="the same old stadium pitch in the rain at night, one warm floodlight, glowing wet reflections, rain streaks"
SALON="a small modest living room at midnight, one warm lamp, an old sofa, a small kitchen behind, plain walls with nothing on them, no posters, no frames"
AUBE="the same old stadium pitch at sunrise, warm golden low sun and long shadows, glowing dew on the grass"
NUITS={ESCALIERS,VIEUX_STADE,CHAMBRE,PLUIE,SALON}
clips=[
("C01","HOOK — 4 h 59, Céleri et le chrono",["CELERI","PATO_BEFORE"],VIEUX_STADE,
 "medium shot: Coach Celeri standing on the pitch looking down at his silver stopwatch held at chest height, hard look, lips slightly parted; Pato arriving behind him out of breath, bent over, hands on his knees, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri looks at the stopwatch at chest height, then at Pato; Pato catches his breath, mouth closed.",
 ("CELERI","Quatre heures cinquante-neuf. T'as de la chance, gamin. Une seconde de plus, et je partais.","dry, hard, loud and clear")),
("C02","Pato tire un pneu dans les escaliers (muet)",["PATO_BEFORE"],ESCALIERS,
 "wide shot from the side: Pato climbing the stadium stairs, pulling a big black tire tied to his waist with a rope, exhausted, mouth closed.",
 "a slow tracking shot following him up the stairs","Pato pulls the heavy tire up three more steps, then collapses face down on the stairs, exhausted.",
 None),
("C03","Céleri : relève-toi",["CELERI","PATO_BEFORE"],ESCALIERS,
 "low angle medium shot: Coach Celeri standing on the stairs above Pato, hands behind his back, hard look, lips slightly parted; Pato lying exhausted on the steps in the foreground, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri looks down at Pato without pity, hands behind his back; Pato lies on the steps, mouth closed.",
 ("CELERI","Relève-toi, minable. Le sol, c'est pas ton ami. Encore dix fois, et sans pleurer.","hard, cold, loud and clear")),
("C04","Golden montre la vidéo au vestiaire",["GOLDEN"],VESTIAIRE_REAL,
 "medium shot: Golden sitting on a white leather seat, laughing, holding his phone up with the screen turned away from the camera towards two blurred teammates (golden apple boys in white and gold kits, smiling, mouths closed), Golden's lips slightly parted. The phone screen is never visible.",
 "a slow push-in on Golden","Golden laughs, holding his phone screen towards his teammates, the screen never visible; the teammates smile, mouths closed.",
 ("GOLDEN","Regardez ce clown qui s'écrase dans les escaliers. Deux millions de vues, ce raté !","mocking, laughing, loud and clear")),
("C05","Pato voit la vidéo",["PATO_BEFORE"],CHAMBRE,
 "medium close-up: Pato sitting on his bed in the dark, his face lit by the glow of the phone he holds low at chest height, the screen turned away from the camera, humiliated then angry, lips slightly parted.",
 "a slow push-in on his face","Pato looks at the phone at chest height, his jaw tightens, then he puts the phone face down on the bed.",
 ("PATO","Rigolez bien, bande de bouffons. Dans six mois, c'est vous qui allez pleurer.","angry, determined, loud and clear")),
("C06","Le trophée : le père de Golden",["MR_GOLDEN","GOLDEN"],PALAIS,
 "medium shot: Mr Golden in front, cold and unimpressed, arms crossed, lips slightly parted; behind him Golden holding a shiny gold trophy, his proud smile starting to fade, mouth closed. The trophy is plain, with no writing.",
 "a slow push-in on Mr Golden","Mr Golden speaks without looking at his son; behind him Golden lowers the trophy, his smile dies, mouth closed.",
 ("MR_GOLDEN","Trois buts ? Le numéro dix d'en face en a mis quatre. Tu me fais honte.","cold, contemptuous, loud and clear")),
("C07","Céleri : le travail gagne des carrières",["CELERI","PATO_BEFORE"],PLUIE,
 "medium shot: Coach Celeri standing in the rain, soaked, arms crossed, hard look, lips slightly parted; behind him, blurred, Pato juggling a ball alone in the rain, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri stands in the rain watching; behind him Pato keeps juggling the ball, mouth closed.",
 ("CELERI","Le talent gagne des matchs, gamin. Le travail, lui, il gagne des carrières.","slow, raspy, loud and clear")),
("C08","Maman rentre à minuit",["MAMAN","PATO_AFTER"],SALON,
 "medium shot: Maman Patate standing in the doorway in her grey cleaning uniform, exhausted, worried and tender, lips slightly parted; Pato in the foreground doing push-ups on the floor, stronger now, mouth closed.",
 "a slow push-in on Maman Patate","Maman Patate leans on the doorframe, exhausted; Pato keeps doing push-ups, mouth closed.",
 ("MAMAN","Il est minuit, mon chéri. Repose-toi un peu, tu vas finir par te tuer.","soft, tired, worried, loud and clear")),
("C09","Pato : quand ce vieux con…",["PATO_AFTER","MAMAN"],SALON,
 "close-up: Pato kneeling on the floor after his push-ups, sweaty, muscular now, looking up at his mother with fire in his eyes, lips slightly parted; Maman Patate blurred in the doorway, mouth closed.",
 "a slow push-in on Pato's face","Pato stays on his knees, breathing hard, looking up; Maman Patate keeps her mouth closed.",
 ("PATO","Je m'arrêterai quand ce vieux con dira mon nom avec respect. Pas avant.","determined, intense, loud and clear")),
("C10","Contrôle parfait de la poitrine (muet)",["PATO_AFTER"],AUBE,
 "medium shot: Pato standing on the old pitch at sunrise, focused, chest out, a ball flying fast towards his chest, mouth closed.",
 "slow motion, static camera","In slow motion, the ball hits Pato's chest, he cushions it perfectly, the ball drops dead at his feet and he stops it under his boot. Same single ball the whole time.",
 None),
("C11","Céleri sourit : t'es prêt",["CELERI","PATO_AFTER"],AUBE,
 "close-up: Coach Celeri smiling for the first time, a small proud smile in his hard face, lips slightly parted; Pato blurred in the background with the ball under his boot, mouth closed.",
 "a slow push-in on Coach Celeri's face","Coach Celeri smiles for the first time; Pato keeps his mouth closed.",
 ("CELERI","Là... t'es prêt, gamin. Six mois que j'attendais de voir ça.","slow, raspy, proud, loud and clear")),
("C12","Pato transformé (le miroir)",["PATO_AFTER"],VESTIAIRE,
 "close-up from the front: Pato looking straight ahead at himself in a mirror, the camera placed where the mirror is, so we see his face from the front with no mirror frame visible, confident, transformed, cold look, lips slightly parted. He does not look into the lens.",
 "a very slow push-in on his face","Pato tightens his white wristband at chest height and stares at himself.",
 ("PATO","Six mois. Plus personne va rire de moi. Plus jamais.","cold, confident, loud and clear")),
("C13","Céleri : la finale",["CELERI","PATO_AFTER"],VIEUX_STADE,
 "medium shot: Coach Celeri walking up to Pato on the pitch at night, serious, lips slightly parted; Pato from behind in the foreground, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri stops in front of Pato, serious; Pato keeps his mouth closed.",
 ("CELERI","Leur attaquant s'est cassé la jambe. Le club du quartier te veut pour la finale. Samedi, quinze heures.","serious, raspy, loud and clear")),
("C14","Pato : contre qui ?",["PATO_AFTER","CELERI"],VIEUX_STADE,
 "close-up: Pato, surprised then intense, lips slightly parted; Coach Celeri blurred in front of him, mouth closed.",
 "a slow push-in on Pato's face","Pato stares at the coach, his eyes narrowing; Coach Celeri keeps his mouth closed.",
 ("PATO","La finale ? Contre qui ? Dis-moi que c'est eux. Dis-moi que c'est ces bouffons en blanc et or.","intense, loud and clear")),
("C15","Céleri : Golden sera là",["CELERI","PATO_AFTER"],VIEUX_STADE,
 "close-up: Coach Celeri with a hard half-smile, lips slightly parted; Pato blurred in the foreground, mouth closed.",
 "a slow push-in on Coach Celeri's face","Coach Celeri nods slowly; Pato keeps his mouth closed.",
 ("CELERI","Contre le Real. Golden sera sur le terrain. Et son père sera en tribune, à te regarder.","slow, raspy, loud and clear")),
("C16","Pato : parfait (gros plan yeux)",["PATO_AFTER"],VIEUX_STADE,
 "extreme close-up of Pato's face, eyes burning with determination, a cold smile, lips slightly parted.",
 "a very slow push-in on his eyes, his mouth always in frame","Pato stares ahead, a cold smile.",
 ("PATO","Parfait. Qu'ils viennent tous. Samedi, je vais les détruire devant tout le stade.","cold, slow, determined, loud and clear")),
]

o=[]; w=o.append
w("# JOUE COMME UNE PATATE — Partie 2 « Six mois » — prompts Grok\n")
w("**Joins à chaque image :** la planche casting (image1) + references/ref_style_visuel.png (image2, style seulement). Image → tu me l'envoies → vidéo Grok Imagine 6 s. Voix seule, un seul perso parle par clip.\n")
for cid,label,refs,dec,shot,cam,action,dia in clips:
    use=", ".join(POS[k] for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    w(f"## {cid} — {label}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (six characters in a row). image2 = STYLE REFERENCE ONLY: copy its lighting, colors and rendering look, never its character, clothes or room. Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet. This scene belongs to the same story as the previous scenes. {STYLE_NUIT if dec in NUITS else STYLE}. {chars} {NOLOGO} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    if dia is None:
        w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame character, no morphing, nobody looks at the camera.\nAction: {action}\nNobody speaks. Total silence: no voice, no music, no sound effects. No subtitles, no text.\n```\n"); continue
    k,l,dl=dia
    K=k.replace('_',' ')
    others=[r for r in refs if not r.startswith(k)]
    shut=" ".join(f"{NOM[r][0]} keeps {NOM[r][1]} mouth closed." for r in others)
    poss="her" if k=="MAMAN" else "his"
    mouth=f" {K} speaks out loud on screen (not a voice-over, not a thought): {poss} mouth opens wide and closes on every syllable, perfectly lip-synced, {poss} mouth stays visible in frame the whole time, nothing in front of {poss} mouth."
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}, {poss} mouth always in frame. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\nOnly {K} speaks ({QUI[k]}). {shut}\n{K}'s voice: {VS[k]}, {dl}, speaks at a lively natural conversational pace with no long pauses between sentences, still articulating every syllable clearly, the whole line lasts about 5 seconds.{mouth}\nAt the very first frame, {K} says once, in French: \"{l}\"\nThen silence, mouth closed, until the end. No other words.\nSound: voice only, recorded dry in a silent studio. Total silence behind the voice: no music, no hum, no drone, no room tone, no ambience, no sound effects. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
print(len(clips),"clips")
