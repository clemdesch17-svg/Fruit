# Partie 2 « Le fondateur » — d'après le doc de l'utilisateur, règles P1 (1 perso parle par clip, 12-15 mots, voix seule)
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, crisp sharp focus, high resolution, highly detailed textures, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_AFTER":"his head is still a real round hairy brown COCONUT (never a human head, no human skin, no human hair): brown coconut-fiber texture all over the head and face, the same kind blue eyes, coconut fibers sculpted into a sharp short beard and a slick quiff, chiseled jaw, intense confident gaze, very muscular athletic body, broad shoulders, V-shaped torso, tailored cream-white suit tight on his chest and arms, open white shirt with a thin gold chain, orange pocket square, gold watch, cream leather shoes",
"FRAISIA_GALA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, a long high sleek ponytail made of bright GREEN strawberry leaves pinned with small pearls (green hair, never red hair), gold hoop earrings, slim glamorous body with red strawberry skin; tonight, instead of her blazer, she wears a shimmering gold satin long gown, elegant and covered up to the neck, and holds a small gold clutch",
"PINO":"golden pineapple head with a sharp handsome face, angular cheekbones, narrow piercing amber eyes, sly smirk, thin trimmed mustache, green leaf crown styled like a tall sleek pompadour, tall lean athletic body with golden pineapple-textured skin, slim electric blue suit, black shirt open at the collar, thin silver chain, silver rings, tinted sunglasses hanging on his shirt, white leather sneakers",
"PRUNEAU":"glossy oval dark plum-purple prune head, deep wrinkles across the whole fruit, face carved into the prune, small round tortoiseshell glasses, neat white goatee, kind eyes with a sly glint, short slightly hunched body with purple prune skin, navy double-breasted suit, burgundy bow tie, white pocket square, black polished shoes, wooden cane with a silver handle"}
POS={"COCO_AFTER":"COCO AFTER, the 2nd from the left (the one in the cream-white suit)","FRAISIA_GALA":"FRAISIA, the 3rd from the left","PINO":"PINO, the 4th from the left","PRUNEAU":"MR PRUNEAU, the 5th from the left"}
NOM={"COCO_AFTER":("Coco","his"),"FRAISIA_GALA":("Fraisia","her"),"PINO":("Pino","his"),"PRUNEAU":("Mr Pruneau","his")}
VS={"COCO":"deep, warm, calm and confident, clear, well articulated","FRAISIA":"high-pitched, nasal, clear diction, normal speed","PINO":"nasal, drawling, smug and cocky, clear diction","PRUNEAU":"very old, thin, trembling, polite"}
GALA="huge glass rooftop venue at night, a giant glowing orange juice-drop shaped sculpture with no letters, a bar with towering orange juice fountains, a few blurred elegant fruit guests in the background, warm golden lights, city lights bokeh"
SCENE="the stage of the same rooftop gala at night: a single white spotlight, a microphone on a stand, a giant glowing orange juice-drop shaped sculpture with no letters behind, dark blurred crowd, city lights bokeh"
COIN="a dark quiet corner of the same rooftop gala at night, behind a pillar, warm golden lights blurred far away"
NOTXT="No text, no letters, no numbers, no logos, no signs, no banners, no watermark anywhere in the image."
# (id, titre, persos à l'image, décor, cadrage image, caméra, action, (qui parle, où il est, réplique, jeu), voix ok via lèvres)
clips=[
("C01","HOOK — Pino se moque du mari",["PINO","FRAISIA_GALA"],GALA,
 "medium shot: Pino on the left, very confident, raising a glass of orange juice, Fraisia on the right holding his arm, proud, both in front of the bar.",
 "a slow push-in on Pino","Pino raises his glass and leans toward Fraisia with a cocky smirk; Fraisia smiles proudly.",
 ("PINO","on the left, the pineapple man in the electric blue suit","Ce soir, je deviens directeur, ma belle. Et toi, t'es au bras du futur boss.","cocky, smug, mocking")),
("C01b","Fraisia l'enfonce",["FRAISIA_GALA","PINO"],GALA,
 "close-up of Fraisia smirking, a glass of orange juice in her hand, Pino blurred behind her shoulder.",
 "a slow push-in on her face","Fraisia rolls her eyes and smirks with contempt, then sips her juice.",
 ("FRAISIA","the strawberry woman in the gold gown","Et pendant ce temps, mon gros tas ramasse ses poils en pleurant. Il me fait pitié.","mean, contemptuous")),
("C02","Pruneau sur scène",["PRUNEAU"],SCENE,
 "medium shot: Mr Pruneau alone on the stage under the spotlight, one hand on his cane, speaking into the microphone, his face and mouth clearly visible.",
 "a slow push-in on his face","Mr Pruneau speaks into the microphone, slow wise nods, looks over his glasses at the crowd.",
 ("PRUNEAU","the old prune man on stage","Il y a douze ans, un inconnu a créé Pulpéa dans un garage. Ce soir, il est là.","respectful, moved, slow")),
("C03","Fraisia veut séduire le patron",["FRAISIA_GALA","PINO"],GALA,
 "medium close-up: Fraisia on the left leaning toward Pino on the right, sneering, fixing her ponytail, Pino smirking, both looking toward the stage.",
 "a slow push-in on Fraisia","Fraisia fixes her ponytail with a greedy smile; Pino smirks, mouth closed.",
 ("FRAISIA","on the left, the strawberry woman in the gold gown","Le patron ? Je parie que c'est un vieux papy fripé. Je le séduis en deux minutes.","greedy, mocking")),
("C03b","Pino a un plan",["PINO","FRAISIA_GALA"],GALA,
 "close-up of Pino adjusting his collar with a cocky smirk, Fraisia blurred behind him.",
 "a slow push-in on Pino's face","Pino adjusts his collar and smirks, sure of himself.",
 ("PINO","the pineapple man in the electric blue suit","Et moi, je lui vends mon jus, je prends sa place, et je t'achète une villa.","cocky, drawling")),
("C04","Pruneau annonce",["PRUNEAU"],SCENE,
 "low-angle close-up: Mr Pruneau at the microphone, raising his cane toward the back of the room, the spotlight beam sweeping the dark crowd, his face and mouth clearly visible.",
 "a slow low-angle push-in","Mr Pruneau raises his cane toward the entrance, proud and solemn, as the spotlight sweeps across the room.",
 ("PRUNEAU","the old prune man on stage","Mesdames et messieurs, levez-vous. Voici l'homme qui a tout créé. Voici le patron !","solemn, proud, louder at the end")),
("C05","ENTRÉE — Fraisia craque sans le reconnaître",["FRAISIA_GALA","COCO_AFTER"],GALA+", a clear central aisle between the guests",
 "medium close-up of Fraisia in the foreground on the left, biting her lip, fascinated; in the background, sharp and lit by the white spotlight, Coco walking down the central aisle in slow motion, guests turning their heads.",
 "a slow rack focus from Fraisia's face to Coco walking in the spotlight, slight slow motion","Fraisia bites her lip, fascinated, fans herself with her hand; behind her, Coco walks slowly and calmly in the spotlight, adjusting his cuff, mouth closed.",
 ("FRAISIA","in the foreground, the strawberry woman in the gold gown","Oh là là... t'as vu ce beau gosse ? Lui, ce soir, il rentre avec moi.","seductive, amazed")),
("C05b","Pino jaloux",["PINO"],GALA,
 "close-up of Pino jealous, flexing his arm in his electric blue suit, looking toward the aisle.",
 "a slow push-in on his face","Pino puffs up his chest and flexes his arm, jealous and vexed.",
 ("PINO","the pineapple man in the electric blue suit","Calme-toi, ma belle, c'est juste un costume. Moi aussi, je suis taillé comme ça.","jealous, vexed, nasal")),
("C06","Coco : « Bonsoir, chou »",["COCO_AFTER"],GALA,
 "medium close-up: Coco standing by a gala table, looking down at someone sitting just out of frame below, calm and confident, subtle half-smile, his face and mouth clearly visible.",
 "a very slow push-in on his face","Coco looks down at Fraisia, calm, a subtle half-smile, adjusts his cuff.",
 ("COCO","the coconut man in the cream-white suit","Bonsoir, chou. Désolé pour le retard... j'avais des poils à ramasser.","calm, confident, a small smile in the voice")),
("C07","Fraisia comprend",["FRAISIA_GALA"],GALA,
 "medium close-up of Fraisia (head and shoulders), shocked, eyes wide open, lips closed, holding a glass of orange juice near her chest.",
 "a slow push-in, always keeping her whole face and mouth in frame","Fraisia talks to someone just off-screen on her left, in shock, her lips moving on every word; her glass slips from her hand and falls out of frame.",
 ("FRAISIA","the strawberry woman in the gold gown","Chou ?! Cette voix... C'est... c'est mon mari ?! Non, c'est pas possible !","shocked, voice breaking")),
("C07b","Pino s'étouffe",["PINO"],GALA,
 "close-up of Pino choking on his orange juice, eyes bulging, juice dripping on his electric blue suit.",
 "a static close-up, slight handheld, his whole face and mouth always in frame","Pino, soaked in juice, stares in disbelief at someone just off-screen on his left and shakes his head; his hands never touch or cover his mouth, no coughing, no spitting.",
 ("PINO","the pineapple man in the electric blue suit","Ton mari ?! Le gros tas du canapé ?! Attends... tu te fous de moi ?!","stunned, panicked, nasal")),
("C08","Coco face à Pino",["COCO_AFTER","PINO"],GALA,
 "medium shot: Coco on the left facing Pino on the right, Coco much taller and calm, Pino sweating, frozen, juice stains on his suit.",
 "a slow push-in on Coco","Coco straightens Pino's collar for him with a subtle half-smile; Pino sweats, frozen.",
 ("COCO","on the left, the coconut man in the cream-white suit","Toi, tu dois être le cavalier. Profite bien du buffet... c'est ton dernier repas gratuit.","calm, ice cold, subtle half-smile")),
("C09","Coco au micro",["COCO_AFTER"],SCENE,
 "medium close-up: Coco on stage in the spotlight, holding a handheld microphone in his right hand just in front of his chin, slightly to the side so his mouth stays fully visible, lips slightly parted as if about to speak, looking down at someone in the crowd, cold and serious, never smiles.",
 "a very slow push-in on his face, his mouth always in frame","Coco speaks into the handheld microphone he already holds near his chin, looking at Fraisia in the crowd, cold, never smiles; he does not move the microphone away from his mouth.",
 ("COCO","the coconut man in the cream-white suit","Ce matin, ma femme m'a appelé gros tas. Ce soir... je suis son patron.","calm, cold, every word weighs")),
("C09b","Promotion annulée",["PRUNEAU"],SCENE,
 "medium close-up: Mr Pruneau on the stage, speaking into a microphone on a stand at the height of his chin, slightly to the side so his mouth stays fully visible, lips slightly parted, cold polite smile, looking over his glasses at someone in the crowd.",
 "a slow push-in on his face","Mr Pruneau speaks into the microphone with a cold polite smile, looking over his glasses; his hands stay on his cane, never near his mouth.",
 ("PRUNEAU","the old prune man","Et Monsieur Pino... votre promotion est annulée. Rendez votre badge à la sortie.","polite, cold, slow")),
("C10","Fraisia supplie",["FRAISIA_GALA"],SCENE.replace("the stage of","the foot of the stage at"),
 "medium close-up: Fraisia at the foot of the stage, looking up, hands joined at chest level (never near her mouth), mascara running down her cheeks, lips slightly parted, her mouth clearly visible.",
 "a slow push-in on her face","Fraisia reaches up toward the stage, crying, trembling lips, desperate fake sweet smile.",
 ("FRAISIA","the strawberry woman in the gold gown","Mon amour, pardon ! Je t'ai toujours aimé, toi et tes poils ! Rentre avec moi !","desperate, crying, fake sweet")),
("C10b","Coco lui renvoie sa phrase",["COCO_AFTER"],SCENE,
 "high-angle medium close-up: Coco on the stage looking down at her, cold and calm, his face and mouth clearly visible.",
 "a very slow push-in on his face","Coco looks down at her, cold and calm, he never smiles.",
 ("COCO","the coconut man in the cream-white suit","Toi, tu bouges pas d'ici. Et ramasse tes paillettes avant que je rentre.","calm, cold, every word weighs")),
("C11","CLIFFHANGER — Pino chuchote",["PINO","FRAISIA_GALA"],COIN,
 "two-shot close-up: Fraisia in the foreground on the right, mascara running, her tears stopping, an evil smile appearing; Pino just behind her left shoulder, leaning close to her, his face turned three-quarters toward the viewer so his whole face and mouth stay clearly visible, sly smile, lips slightly parted.",
 "a very slow push-in on both faces","Pino, close behind her shoulder, speaks low to her, his face and mouth always visible; Fraisia stops crying and slowly smiles, evil.",
 ("PINO","on the left, the pineapple man","Sèche tes larmes, ma belle. Il a signé ce matin. Son argent... il est à nous.","low, sly, close to her ear")),
]
o=[]; w=o.append
w("# LE COCO QU'ELLE A JETÉ — Partie 2 « Le fondateur » — prompts Grok\n")
w("**Joins à chaque image :** la planche casting (image1). Image → tu me l'envoies → vidéo Grok Imagine 6 s. Voix seule, un seul perso parle par clip.\n")
for cid,label,refs,dec,shot,cam,action,dia in clips:
    use=", ".join(POS[k] for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    ref2=" image2 = COCO AFTER alone: copy exactly his round hairy coconut head, his face, his quiff and beard from image2." if "COCO_AFTER" in refs else ""
    w(f"## {cid} — {label}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (five characters in a row).{ref2} Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet: same face, same fruit head, same body, same colors, same outfit, except where the description below changes the outfit. This scene belongs to the same story as the previous scenes. {STYLE}. {chars} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    k,pos,l,dl=dia
    others=[r for r in refs if not r.startswith(k)]
    shut=" ".join(f"{NOM[r][0]} keeps {NOM[r][1]} mouth closed." for r in others)
    poss="her" if k=="FRAISIA" else "his"
    mouth=f" {k} speaks out loud on screen (not a voice-over, not a thought): {poss} mouth opens and closes on every syllable, perfectly lip-synced, {poss} mouth stays visible in frame the whole time."+(" His beard is short so his lips are clearly visible: his mouth opens wide on every word, teeth visible, strong jaw movement." if k=="COCO" else "")
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\nOnly {k} speaks ({pos}). {shut}\n{k}'s voice: {VS[k]}, {dl}, pronounces every word distinctly, the sentence lasts about 5 seconds.{mouth}\nAt the very first frame, {k} says once, in French: \"{l}\"\nThen silence, mouth closed, until the end. No other words.\nSound: voice only. No music, no sound effects, no background noise. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
print(len(clips),"clips")
