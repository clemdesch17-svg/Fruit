# JOUE COMME UNE PATATE — Partie 3 « Le Clasico » (d'après le doc de l'utilisateur)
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
STYLE_NUIT=STYLE
C["COMMENTATOR"]="50-year-old orange man with bright glossy orange citrus skin, a big round orange head with a small green leaf on top, bushy black moustache, huge excited eyes, plain navy blazer over a white shirt, a thin black headset with the small microphone placed far on the side of his cheek, never in front of his mouth"
POS["COMMENTATOR"]="the COMMENTATOR (new character, not on the sheet, described below)"
NOM["COMMENTATOR"]=("the commentator","his")
QUI["COMMENTATOR"]="the orange commentator in the navy blazer"
VS["COMMENTATOR"]="powerful excited sports commentator man of 50, booming voice"
STADE="an old packed neighborhood football stadium at golden hour, warm low sun and lens flare, floodlights already on, a roaring blurred crowd of fruit fans, red and blue smoke flares on one side and white and gold smoke on the other, no advertising boards, no banners with writing"
CABINE="a small commentary booth with a big open window overlooking the packed stadium at golden hour, warm low sun, blurred crowd and pitch behind, a plain desk, no screens with writing"
BANC="the bench at the side of the pitch of the packed stadium at golden hour, warm low sun, blurred crowd behind"
VIP="the VIP box of the old stadium at golden hour, warm low sun, blurred crowd below, plain walls"
TUNNEL="a narrow concrete players' tunnel under the stadium, warm golden light at the far end, dark walls, no signs"
PELOUSE="the grass pitch of the packed stadium at golden hour, warm low sun with long shadows, blurred roaring crowd behind"
NUITS=set()
FC="other FC players: fruit boys in plain red and blue striped kits"
REAL="Real players: apple boys in plain white and gold kits"
clips=[
("C01","HOOK — le stade plein (muet, drone)",["GOLDEN","PATO_AFTER"],STADE,
 "very wide aerial shot of the packed old stadium, players lined up small on the pitch, smoke flares, golden sun. Nobody close to the camera.",
 "a fast drone dive towards the pitch","The drone camera dives fast over the roaring crowd towards the pitch, smoke flares drifting.",
 None),
("C02","Commentateur : bienvenue au Clasico",["COMMENTATOR"],CABINE,
 "medium close-up: the commentator in his booth, leaning towards the window, huge excited eyes, both hands on the desk, lips slightly parted.",
 "a quick push-in on the commentator","The commentator leans forward, excited, hands on the desk.",
 ("COMMENTATOR","Bienvenue au Clasico des jeunes ! Le Real contre le club du quartier, et ce soir ça va saigner !","hyped, booming, loud and clear")),
("C03","Golden dribble trois joueurs (muet)",["GOLDEN"],PELOUSE,
 f"low angle medium shot: Golden running fast with the ball at his feet towards the camera, three FC defenders around him ({FC}), mouth closed.",
 "a fast low tracking shot running backwards in front of him","At real speed, Golden dribbles past three defenders one after the other with quick feints, the single ball stays glued to his feet, then he looks up at the goal.",
 None),
("C04","But de Golden (muet)",["GOLDEN"],PELOUSE,
 "medium shot from behind the goal net: Golden in front of the goal, about to shoot, the goalkeeper diving, mouth closed.",
 "static camera behind the net","At real speed, Golden strikes the ball hard, the ball flies past the diving goalkeeper and slams into the net right in front of the camera, the net bulges.",
 None),
("C05","Commentateur : 1-0",["COMMENTATOR"],CABINE,
 "close-up: the commentator jumping up from his chair, arms raised, huge eyes, lips slightly parted.",
 "a quick push-in on his face","The commentator jumps up, arms raised, ecstatic.",
 ("COMMENTATOR","Golden ! Encore lui ! Un à zéro pour le Real, ce gamin est complètement injouable !","explosive, booming, loud and clear")),
("C06","Golden nargue Pato sur le banc",["GOLDEN","PATO_AFTER"],BANC,
 "medium shot: Golden standing in front of the bench, celebrating, arms wide, mocking smile, leaning towards Pato, lips slightly parted; Pato sitting on the bench in a red and blue tracksuit jacket over his kit, jaw tight, mouth closed.",
 "a slow push-in on Golden","Golden leans towards Pato, arms wide, mocking; Pato stays seated, jaw tight.",
 ("GOLDEN","Tu regardes, le raté ? Profite bien du banc, c'est la seule place que tu mérites !","mocking, cruel, loud and clear")),
("C07","Pato serre les dents (muet, réaction)",["PATO_AFTER"],BANC,
 "close-up: Pato sitting on the bench, eyes locked on the pitch, jaw clenched, fists squeezing his knees, mouth closed.",
 "a very slow push-in on his eyes","Pato breathes slowly, his jaw tightens, his eyes never leave the pitch.",
 None),
("C08","M. Golden en tribune VIP : 2-0",["MR_GOLDEN"],VIP,
 "medium shot: Mr Golden sitting in a white leather seat in the VIP box, laughing, a glass of orange juice held low at his chest, lips slightly parted.",
 "a slow push-in on Mr Golden","Mr Golden laughs, relaxed, the glass stays low at his chest.",
 ("MR_GOLDEN","Deux à zéro. Et leur petit minable chauffe le banc. Tout est parfaitement normal.","smug, contemptuous, loud and clear")),
("C09","Maman serre son écharpe (muet, réaction)",["MAMAN"],STADE,
 "close-up: Maman Patate in the crowd, squeezing her blue and red knitted scarf with both hands against her chest, worried, praying eyes, mouth closed.",
 "a slow push-in on her face","Maman Patate squeezes her scarf, worried, her lips tremble but stay closed.",
 None),
("C10","Mi-temps, tunnel : Céleri",["CELERI","PATO_AFTER"],TUNNEL,
 "medium close-up: Coach Celeri grabbing Pato's jersey at chest height with one hand, face to face, intense, lips slightly parted; Pato seen in profile, mouth closed.",
 "a slow push-in on Coach Celeri","Coach Celeri holds Pato's jersey and stares into his eyes; Pato keeps his mouth closed.",
 ("CELERI","Six mois à cinq heures du matin. Maintenant, tu vas sortir et leur montrer pourquoi.","intense, raspy, loud and clear")),
("C11","Pato entre sur le terrain (muet)",["PATO_AFTER"],TUNNEL,
 "medium shot from behind: Pato walking out of the dark tunnel towards the bright golden light of the pitch, mouth closed.",
 "a smooth tracking shot following him from behind out of the tunnel","Pato walks out of the tunnel into the blinding golden light, the roaring crowd appears around him.",
 None),
("C12","Commentateur : l'entrée de Pato",["COMMENTATOR"],CABINE,
 "medium close-up: the commentator pointing down at the pitch with one hand at shoulder height, mocking grin, lips slightly parted.",
 "a quick push-in on the commentator","The commentator points at the pitch, amused.",
 ("COMMENTATOR","Changement côté quartier ! C'est le gamin de la vidéo, celui qui tombe dans les escaliers !","amused, booming, loud and clear")),
("C13","Pato prend le ballon à Golden (muet)",["PATO_AFTER","GOLDEN"],PELOUSE,
 "medium shot: Golden dribbling with the ball, Pato sprinting in from the side to tackle him, both mouths closed.",
 "a fast handheld tracking shot","At real speed, Pato steals the ball cleanly from Golden's feet, spins around him and sprints away; Golden is left frozen, turning around. One single ball.",
 None),
("C14","Frappe en pleine lucarne (muet)",["PATO_AFTER"],PELOUSE,
 "low angle medium shot: Pato about to strike the ball outside the box, his leg pulled back, the goal behind, mouth closed.",
 "a fast camera whip following the ball to the goal","At real speed, Pato strikes the ball with power, the ball curls and flies into the top corner of the net, the net shakes. One single ball.",
 None),
("C15","Commentateur : BUT 2-1",["COMMENTATOR"],CABINE,
 "close-up: the commentator standing, both fists in the air, screaming with joy, lips wide open.",
 "a quick push-in on his face","The commentator screams with joy, fists in the air.",
 ("COMMENTATOR","But ! Il a marqué ! Le gamin de la vidéo a marqué ! Deux à un, le stade se réveille !","screaming, explosive, loud and clear")),
("C16","Tête plongeante 2-2 (muet)",["PATO_AFTER"],PELOUSE,
 "medium shot from the side in front of the goal: Pato flying horizontally in a diving header, the ball coming towards his head, the goalkeeper behind, mouth closed.",
 "a fast tracking shot along the dive","At real speed, Pato's diving header hits the ball, the ball flies into the net past the goalkeeper, Pato lands on the grass. One single ball.",
 None),
("C17","Commentateur : 2-2 le stade explose",["COMMENTATOR"],CABINE,
 "close-up: the commentator hitting the desk with both hands, eyes wide, ecstatic, lips wide open.",
 "a quick push-in on his face","The commentator bangs the desk with both hands, ecstatic.",
 ("COMMENTATOR","Deux partout ! Deux partout ! Le vieux stade explose, je n'ai jamais vu une chose pareille !","screaming, ecstatic, loud and clear")),
("C18","M. Golden hurle sur son fils",["MR_GOLDEN"],VIP,
 "medium shot: Mr Golden standing up in the VIP box, furious, red face, one hand gripping the railing, shouting towards the pitch, lips wide open.",
 "a slow push-in on Mr Golden","Mr Golden stands up, furious, shouting towards the pitch, one hand on the railing.",
 ("MR_GOLDEN","Tu te fais humilier par le fils de ma femme de ménage ? Espèce d'incapable, t'es la honte !","furious, shouting, loud and clear")),
("C19","Golden : tu vas payer",["GOLDEN"],PELOUSE,
 "extreme close-up of Golden on the pitch, tears of rage in his eyes, staring at someone off-screen, jaw tight, lips slightly parted.",
 "a very slow push-in on his eyes","Golden stares, tears of rage running down, breathing hard.",
 ("GOLDEN","Toi... tu vas payer. Je te jure, sur ma vie, que tu vas le payer.","dark, trembling with rage, loud and clear")),
("C20","Le tacle par derrière (muet)",["GOLDEN","PATO_AFTER"],PELOUSE,
 "medium shot from the side: Pato running with the ball, Golden sprinting behind him, both mouths closed.",
 "a fast tracking shot","At real speed, Golden slides in from behind and hits Pato's ankle, Pato falls hard on the grass and rolls; no blood, no injury shown. One single ball.",
 None),
("C21","Commentateur : c'est terrible",["COMMENTATOR"],CABINE,
 "close-up: the commentator frozen in shock, one hand on his head, eyes wide, lips slightly parted.",
 "a slow push-in on his face","The commentator slowly puts a hand on his head, shocked.",
 ("COMMENTATOR","Oh non... C'est terrible. Pato reste au sol. Il se tient la cheville. Il ne se relève pas.","shocked, slow then heavy, loud and clear")),
("C22","Pato au sol, la civière arrive (muet)",["PATO_AFTER"],PELOUSE,
 "high angle close-up: Pato lying on the grass, holding his ankle with both hands, eyes closed in pain, mouth closed; blurred medics running in with a stretcher.",
 "a slow overhead crane shot rising up","Pato lies on the grass holding his ankle in pain, medics arrive with a stretcher and kneel beside him. No blood.",
 None),
]

o=[]; w=o.append
w("# JOUE COMME UNE PATATE — Partie 2 « Six mois » — prompts Grok\n")
w("**Joins à chaque image :** la planche casting (image1) + references/ref_style_visuel.png (image2, style seulement). Image → tu me l'envoies → vidéo Grok Imagine 6 s. Voix seule, un seul perso parle par clip.\n")
for cid,label,refs,dec,shot,cam,action,dia in clips:
    use=", ".join(POS[k] for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    if refs==["COMMENTATOR"]:
        w(f"## {cid} — {label}\n**IMAGE (Grok Image, 9:16) — joindre SEULEMENT la réf. de style (pas la planche) :**\n```\nCreate one single vertical 9:16 image, no comment. The attached image = STYLE REFERENCE ONLY: copy its lighting, colors and rendering look, never its character, clothes or room. {STYLE}. Show one single new character, the COMMENTATOR: premium stylized 3D animated movie character, Pixar / DreamWorks quality, {C['COMMENTATOR']}. Plain clothes, no logos, no badge, no letters. SHOT: {shot} Setting: {dec}. He does not look at the camera. {NOTXT}\n```\n")
    else:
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
