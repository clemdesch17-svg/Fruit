# Partie 2 « Le fondateur » — d'après le doc de l'utilisateur, règles P1 (1 perso parle par clip, 12-15 mots, voix seule)
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, crisp sharp focus, high resolution, highly detailed textures, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_AFTER":"the same round brown coconut head and the same kind blue eyes, coconut fibers sculpted into a sharp short beard and a slick quiff, chiseled jaw, intense confident gaze, very muscular athletic body, broad shoulders, V-shaped torso, tailored cream-white suit tight on his chest and arms, open white shirt with a thin gold chain, orange pocket square, gold watch, cream leather shoes",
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
("C01","HOOK — Pino et Fraisia au gala",["PINO","FRAISIA_GALA"],GALA,
 "medium shot: Pino on the left, very confident, raising a glass of orange juice, Fraisia on the right holding his arm, proud, both in front of the bar.",
 "a slow push-in on Pino","Pino raises his glass and leans toward Fraisia with a cocky smirk; Fraisia smiles proudly.",
 ("PINO","on the left, the pineapple man in the electric blue suit","Ce soir, je deviens directeur, ma belle. Et toi, t'es au bras du futur boss.","cocky, smug")),
("C01b","Fraisia se moque",["FRAISIA_GALA","PINO"],GALA,
 "close-up of Fraisia smirking, a glass of orange juice in her hand, Pino blurred behind her shoulder.",
 "a slow push-in on her face","Fraisia rolls her eyes and smirks, mocking, then sips her juice.",
 ("FRAISIA","the strawberry woman in the gold gown","Et pendant ce temps, mon gros coco ramasse ses poils sur le canapé. Parfait.","mean, mocking")),
("C02","Pruneau sur scène",["PRUNEAU"],SCENE,
 "medium shot: Mr Pruneau alone on the stage under the spotlight, one hand on his cane, speaking into the microphone, his face and mouth clearly visible.",
 "a slow push-in on his face","Mr Pruneau speaks into the microphone, slow wise nods, looks over his glasses at the crowd.",
 ("PRUNEAU","the old prune man on stage","Il y a douze ans, un inconnu a créé Pulpéa dans un tout petit garage.","respectful, moved, slow")),
("C03","Fraisia ricane",["FRAISIA_GALA","PINO"],GALA,
 "medium close-up: Fraisia on the left leaning toward Pino on the right, sneering, a hand near her mouth, Pino smirking, both looking toward the stage.",
 "a slow push-in on Fraisia","Fraisia leans to Pino and sneers with contempt; Pino smirks, mouth closed.",
 ("FRAISIA","on the left, the strawberry woman in the gold gown","Sûrement un vieux papy tout fripé, plein de fric et moche comme un pou.","mean, contemptuous")),
("C03b","Pino frime",["PINO","FRAISIA_GALA"],GALA,
 "close-up of Pino adjusting his sunglasses on his shirt with a cocky smirk, Fraisia blurred behind him.",
 "a slow push-in on Pino's face","Pino adjusts his collar and smirks, sure of himself.",
 ("PINO","the pineapple man in the electric blue suit","Vieux ou pas, je vais le charmer, ce papy. Ma promo, elle est déjà dans la poche.","cocky, drawling")),
("C04","Pruneau annonce",["PRUNEAU"],SCENE,
 "low-angle close-up: Mr Pruneau at the microphone, raising his cane toward the back of the room, the spotlight beam sweeping the dark crowd, his face and mouth clearly visible.",
 "a slow low-angle push-in","Mr Pruneau raises his cane toward the entrance, proud and solemn, as the spotlight sweeps across the room.",
 ("PRUNEAU","the old prune man on stage","Ce soir, il sort enfin de l'ombre. Mesdames et messieurs... voici le patron de Pulpéa !","solemn, proud, louder at the end")),
("C05","ENTRÉE DE COCO (ralenti)",["COCO_AFTER"],GALA+", a clear central aisle between the guests",
 "low-angle full shot: Coco walking slowly down the central aisle toward the stage, caught in the white spotlight, guests turning their heads, his face and mouth clearly visible.",
 "a slow low-angle tracking shot backward in front of him, slight slow motion","Coco walks slowly and calmly, adjusts his cuff, a subtle half-smile; the guests turn around, amazed.",
 ("COCO","the coconut man in the cream-white suit","Bonsoir à tous. Pardon pour le retard... j'avais un canapé à ranger.","calm, confident, a small smile in the voice")),
("C06","Fraisia le reconnaît",["FRAISIA_GALA"],GALA,
 "close-up of Fraisia frozen in shock, eyes wide open, mouth open, her glass of orange juice slipping from her fingers.",
 "a fast push-in on her face","Fraisia freezes, eyes wide; her glass slips from her hand and falls out of frame.",
 ("FRAISIA","the strawberry woman in the gold gown","C'est... c'est mon mari ?! Non... c'est pas possible, c'est mon mari !","shocked, voice breaking")),
("C06b","Pino s'étouffe",["PINO"],GALA,
 "close-up of Pino choking on his orange juice, eyes bulging, juice dripping on his electric blue suit.",
 "a quick push-in on his face","Pino coughs, stunned, wipes his mouth, then stares at the stage in disbelief.",
 ("PINO","the pineapple man in the electric blue suit","Ton mari ?! Le gros poilu du canapé ?! Tu te fous de moi ?!","stunned, panicked, nasal")),
("C07","Coco au micro",["COCO_AFTER"],SCENE,
 "medium close-up: Coco on stage at the microphone, in the spotlight, looking down at someone in the crowd, calm and cold, his face and mouth clearly visible.",
 "a very slow push-in on his face","Coco holds the microphone stand and looks at Fraisia in the crowd, calm, never smiles.",
 ("COCO","the coconut man in the cream-white suit","J'ai créé Pulpéa pour une seule femme. Ce matin encore, elle me trouvait trop poilu.","calm, cold, every word weighs")),
("C08","Fraisia supplie",["FRAISIA_GALA"],SCENE.replace("the stage of","the foot of the stage at"),
 "medium close-up: Fraisia at the foot of the stage, looking up, hands joined, fake tears in her eyes.",
 "a slow push-in on her face","Fraisia reaches up toward the stage, fake tears, desperate fake sweet smile.",
 ("FRAISIA","the strawberry woman in the gold gown","Mon amour ! Pourquoi tu m'as jamais rien dit ? Je suis ta femme, quand même !","desperate, fake sweet")),
("C08b","La réponse de Coco",["COCO_AFTER"],SCENE,
 "high-angle medium close-up: Coco on the stage looking down at her, sad and cold, his face and mouth clearly visible.",
 "a very slow push-in on his face","Coco looks down at her, sad and cold, he never smiles.",
 ("COCO","the coconut man in the cream-white suit","Je voulais savoir si tu m'aimais sans l'argent. Ce soir, j'ai ma réponse.","calm, sad, cold, never smiles")),
("C09","Coco et Pino",["COCO_AFTER","PINO"],GALA,
 "medium shot: Coco on the left walking up to Pino on the right, Coco much taller and calm, Pino sweating, frozen.",
 "a slow push-in on Coco","Coco stops in front of Pino and straightens his collar for him with a subtle half-smile; Pino sweats, frozen.",
 ("COCO","on the left, the coconut man in the cream-white suit","Et toi, le cavalier... t'as l'air très sympa. Profite bien, c'est ta dernière soirée.","calm, ice cold, subtle half-smile")),
("C09b","Promotion annulée",["PRUNEAU"],SCENE,
 "medium close-up: Mr Pruneau at the microphone, adjusting his glasses, cold polite smile, his face and mouth clearly visible.",
 "a slow push-in on his face","Mr Pruneau adjusts his glasses and speaks with a cold polite smile.",
 ("PRUNEAU","the old prune man on stage","Monsieur Pino, votre promotion est annulée. Vous pouvez rendre votre badge ce soir.","polite, cold, slow")),
("C10","Fraisia s'accroche",["FRAISIA_GALA","COCO_AFTER"],GALA,
 "medium close-up: Fraisia on the left grabbing Coco's sleeve with both hands, mascara running down her cheeks, Coco on the right not looking at her.",
 "a slow push-in on Fraisia","Fraisia clings to his sleeve, crying, trembling lips; Coco stays still, mouth closed.",
 ("FRAISIA","on the left, the strawberry woman in the gold gown","Rentre avec moi, je t'en supplie... Je ferai tout ce que tu veux, chou.","crying, trembling")),
("C10b","Coco la laisse",["COCO_AFTER","FRAISIA_GALA"],GALA,
 "medium close-up: Coco on the right calmly removing Fraisia's hand from his sleeve, Fraisia on the left in tears.",
 "a slow push-in on Coco","Coco gently removes her hand from his sleeve, calm and cold; Fraisia sobs, mouth closed.",
 ("COCO","on the right, the coconut man in the cream-white suit","Moi, je rentre. Toi, tu restes ici... et tu passes l'aspirateur.","calm, cold, every word weighs")),
("C11","CLIFFHANGER — Pino chuchote",["PINO","FRAISIA_GALA"],COIN,
 "close-up: Pino on the left leaning to Fraisia's ear, sly smile; Fraisia on the right, mascara running, her tears stopping, an evil smile appearing.",
 "a very slow push-in on both faces","Pino leans to her ear and speaks low; Fraisia stops crying and slowly smiles, evil.",
 ("PINO","on the left, the pineapple man","Calme-toi, ma belle. Il a signé ce matin. Tout son argent... il est à nous.","low, sly, close to her ear")),
]
o=[]; w=o.append
w("# LE COCO QU'ELLE A JETÉ — Partie 2 « Le fondateur » — prompts Grok\n")
w("**Joins à chaque image :** la planche casting (image1). Image → tu me l'envoies → vidéo Grok Imagine 6 s. Voix seule, un seul perso parle par clip.\n")
for cid,label,refs,dec,shot,cam,action,dia in clips:
    use=", ".join(POS[k] for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    w(f"## {cid} — {label}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (five characters in a row). Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet: same face, same fruit head, same body, same colors, same outfit, except where the description below changes the outfit. This scene belongs to the same story as the previous scenes. {STYLE}. {chars} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    k,pos,l,dl=dia
    others=[r for r in refs if not r.startswith(k)]
    shut=" ".join(f"{NOM[r][0]} keeps {NOM[r][1]} mouth closed." for r in others)
    mouth=" His lips move clearly through his short beard." if k=="COCO" else ""
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\nOnly {k} speaks ({pos}). {shut}\n{k}'s voice: {VS[k]}, {dl}, pronounces every word distinctly, the sentence lasts about 5 seconds.{mouth}\nAt the very first frame, {k} says once, in French: \"{l}\"\nThen silence, mouth closed, until the end. No other words.\nSound: voice only. No music, no sound effects, no background noise. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
print(len(clips),"clips")
