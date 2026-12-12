# Partie 3 FINALE « Les 12 euros » (fusion P3+P4 du doc) — d'après le doc de l'utilisateur, règles P1 (1 perso parle par clip, 12-15 mots, voix seule)
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, crisp sharp focus, high resolution, highly detailed textures, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_AFTER":"his head is still a real round hairy brown COCONUT (never a human head, no human skin, no human hair): brown coconut-fiber texture all over the head and face, the same kind blue eyes, coconut fibers sculpted into a sharp short beard and a slick quiff, chiseled jaw, intense confident gaze, very muscular athletic body, broad shoulders, V-shaped torso, tailored cream-white suit tight on his chest and arms, open white shirt with a thin gold chain, orange pocket square, gold watch, cream leather shoes",
"FRAISIA_GALA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, a long high sleek ponytail made of bright GREEN strawberry leaves pinned with small pearls (green hair, never red hair), gold hoop earrings, slim glamorous body with red strawberry skin; tonight, instead of her blazer, she wears a shimmering gold satin long gown, elegant and covered up to the neck, and holds a small gold clutch",
"PINO":"golden pineapple head with a sharp handsome face, angular cheekbones, narrow piercing amber eyes, sly smirk, thin trimmed mustache, green leaf crown styled like a tall sleek pompadour, tall lean athletic body with golden pineapple-textured skin, slim electric blue suit, black shirt open at the collar, thin silver chain, silver rings, tinted sunglasses hanging on his shirt, white leather sneakers",
"FRAISIA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, a long high sleek ponytail made of bright GREEN strawberry leaves (green hair, never red hair), gold hoop earrings, slim glamorous body with red strawberry skin, cropped ivory blazer over a red satin blouse buttoned up high and fully tucked in, elegant and covered, high-waisted ivory trousers, red stiletto heels, gold bracelets",
"PRUNEAU":"glossy oval dark plum-purple prune head, deep wrinkles across the whole fruit, face carved into the prune, small round tortoiseshell glasses, neat white goatee, kind eyes with a sly glint, short slightly hunched body with purple prune skin, navy double-breasted suit, burgundy bow tie, white pocket square, black polished shoes, wooden cane with a silver handle"}
POS={"COCO_AFTER":"COCO AFTER, the 2nd from the left (the one in the cream-white suit)","FRAISIA_GALA":"FRAISIA, the 3rd from the left","FRAISIA":"FRAISIA, the 3rd from the left","PINO":"PINO, the 4th from the left","PRUNEAU":"MR PRUNEAU, the 5th from the left"}
NOM={"COCO_AFTER":("Coco","his"),"FRAISIA_GALA":("Fraisia","her"),"FRAISIA":("Fraisia","her"),"PINO":("Pino","his"),"PRUNEAU":("Mr Pruneau","his")}
VS={"COCO":"deep, warm, calm and confident, clear, well articulated","FRAISIA":"high-pitched, nasal, clear diction, normal speed","PINO":"nasal, drawling, smug and cocky, clear diction","PRUNEAU":"very old, thin, trembling, polite"}
GALA="huge glass rooftop venue at night, a giant glowing orange juice-drop shaped sculpture with no letters, a bar with towering orange juice fountains, a few blurred elegant fruit guests in the background, warm golden lights, city lights bokeh"
SCENE="the stage of the same rooftop gala at night: a single white spotlight, a microphone on a stand, a giant glowing orange juice-drop shaped sculpture with no letters behind, dark blurred crowd, city lights bokeh"
COIN="a dark quiet corner of the same rooftop gala at night, behind a pillar, warm golden lights blurred far away"
NOTXT="No text, no letters, no numbers, no logos, no signs, no banners, no watermark anywhere in the image."
# (id, titre, persos à l'image, décor, cadrage image, caméra, action, (qui parle, où il est, réplique, jeu), voix ok via lèvres)
SALON="the same small cluttered living room at noon: worn orange sofa covered in coconut fibers and crumbs, coffee table, open kitchen in the background, bright midday light through the window"
LAPTOP=" An open laptop on the coffee table, its screen facing away from the camera: we only see the plain back of the laptop."
BUREAU="an elegant dark wood office in the morning, big window over the city, warm desk lamp, a tidy empty desk, no papers, no screens"
PORTE="the front door of the same small living room at noon, wide open, bright daylight outside, worn orange sofa covered in coconut fibers visible inside"
clips=[
("C01","HOOK — Pino attend midi",["PINO","FRAISIA"],SALON,
 "medium shot: Pino sprawled on the worn orange sofa, feet on the coffee table, greedy grin, Fraisia sitting next to him, both looking at the laptop."+LAPTOP,
 "a quick push-in on Pino","Pino rubs his hands together, greedy grin, eyes on the laptop; Fraisia smiles, mouth closed.",
 ("PINO","the pineapple man in the electric blue suit","Dans deux minutes, ma belle, tout l'argent de ton mari arrive sur mon compte.","greedy, cocky, excited")),
("C01b","Fraisia : le pigeon",["FRAISIA","PINO"],SALON,
 "close-up of Fraisia on the sofa, smug evil smile, lips slightly parted, Pino blurred next to her.",
 "a slow push-in on her face","Fraisia smirks and flips her green ponytail, proud of herself.",
 ("FRAISIA","the strawberry woman in the ivory blazer","Et il a signé sans lire. Une procuration, mon chéri. Le pigeon parfait.","mean, smug, mocking")),
("C02","Pruneau a le téléphone de Pino",["PRUNEAU","COCO_AFTER"],BUREAU,
 "medium shot: Mr Pruneau in the foreground on the left holding a phone (screen facing away from the camera), lips slightly parted, Coco standing on the right by the window, arms crossed, mouth closed.",
 "a slow push-in on Mr Pruneau","Mr Pruneau raises the phone, screen turned away from the camera, serious; Coco listens, mouth closed.",
 ("PRUNEAU","on the left, the old prune man","Patron, Pino a rendu son téléphone hier soir. Il y a un vocal. Écoutez.","serious, slow, a little worried")),
("C03","Le vocal de Fraisia (hier soir)",["FRAISIA_GALA"],COIN,
 "medium close-up: Fraisia in her gold gown, holding a phone flat at chest level (screen facing away from the camera, never near her mouth), evil smile, lips slightly parted.",
 "a slow push-in on her face","Fraisia records a voice message, speaking loud and clear toward the phone she holds at chest level, evil smile; the phone never covers her mouth.",
 ("FRAISIA","the strawberry woman in the gold gown","C'est bon, mon cœur, il a signé. Demain à midi, on prend tout son argent.","evil, delighted, loud and clear")),
("C04","Coco comprend",["COCO_AFTER"],BUREAU,
 "close-up of Coco by the window, cold, hurt, jaw clenched, lips slightly parted, never smiles.",
 "a very slow push-in on his face, his mouth always in frame","Coco stares out of the window, hurt then cold, he never smiles.",
 ("COCO","the coconut man in the cream-white suit","Hier soir, ma femme m'a pas pardonné. Elle a fait semblant... pour me voler.","hurt, cold, slow")),
("C04b","11 h 58",["PRUNEAU"],BUREAU,
 "medium close-up: Mr Pruneau looking at his gold pocket watch (no numbers visible), worried, lips slightly parted.",
 "a slow push-in on his face","Mr Pruneau glances at the phone in his hand (screen facing away from the camera), then turns his head toward Coco, worried; the phone never covers his mouth.",
 ("PRUNEAU","the old prune man","Il est onze heures cinquante-huit, patron. L'argent part dans deux minutes. On bloque ?","worried, urgent but polite")),
("C05","Coco laisse faire",["COCO_AFTER"],BUREAU,
 "close-up of Coco turning from the window, a cold confident half-smile appearing, lips slightly parted.",
 "a very slow push-in on his face, his mouth always in frame","Coco turns to Mr Pruneau, calm, a cold half-smile.",
 ("COCO","the coconut man in the cream-white suit","Non. Laisse partir. Je veux voir leur tête quand ils verront le compte.","calm, cold, a small smile in the voice")),
("C06","Midi",["FRAISIA","PINO"],SALON,
 "medium shot: Fraisia jumping up from the sofa, excited, clapping, lips parted; Pino next to her, finger above the laptop."+LAPTOP,
 "a quick push-in on Fraisia","Fraisia, seated on the sofa, claps her hands with excitement, looking at Pino; her hands stay at chest level, never near her mouth; Pino keeps his mouth closed.",
 ("FRAISIA","the strawberry woman in the ivory blazer","Il est midi, mon chéri ! Ce soir, on dort dans une villa avec piscine !","excited, greedy, loud")),
("C07","12 euros",["PINO","FRAISIA"],SALON,
 "close-up of Pino frozen in front of the laptop, eyes bulging, sweating, lips parted, Fraisia blurred behind him."+LAPTOP,
 "a fast push-in on his face, his mouth always in frame","Pino stares at the laptop in total shock, sweat drops, his hands far from his mouth.",
 ("PINO","the pineapple man in the electric blue suit","Attends... douze euros ?! Il y a douze euros sur son compte ! C'est quoi ce délire ?!","panicked, shocked")),
("C08","Coco entre",["COCO_AFTER","PRUNEAU"],PORTE,
 "low-angle medium shot: Coco standing just inside the open front door, his face and mouth well lit by the warm light of the room, calm and powerful, lips slightly parted, Mr Pruneau just behind his shoulder with his cane, mouth closed.",
 "a slow low-angle push-in on Coco","Coco steps in through the door, calm and cold; Mr Pruneau keeps his mouth closed.",
 ("COCO","the coconut man in the cream-white suit","Rien n'est à mon nom, chou. Ni la boîte, ni la maison. Même pas le canapé.","calm, cold, a small smile in the voice")),
("C09","La preuve",["PRUNEAU","COCO_AFTER"],PORTE,
 "medium close-up: Mr Pruneau in the doorway holding Pino's phone at chest height, well away from his face (screen facing away from the camera), cold polite smile, his face and mouth well lit, lips slightly parted, Coco blurred behind him.",
 "a slow push-in on Mr Pruneau","Mr Pruneau shows the phone at chest height, never near his mouth, cold polite smile; Coco keeps his mouth closed.",
 ("PRUNEAU","the old prune man","Tout appartient à la fondation. Et sa signature, c'est la preuve. La police arrive.","cold, polite, slow, loud and clear")),
("C10","Pino balance Fraisia",["PINO","FRAISIA"],SALON,
 "medium shot: Pino standing next to the sofa, pointing at Fraisia with one hand at chest height, panicked, lips parted; Fraisia shocked, mouth closed.",
 "a quick push-in on Pino","Pino points at Fraisia, panicking; his hands never touch his mouth; Fraisia keeps her mouth closed.",
 ("PINO","the pineapple man in the electric blue suit","C'est elle ! C'est son idée à elle ! Moi, j'ai juste cliqué sur le bouton !","panicked, cowardly, loud and clear")),
("C10b","Fraisia : espèce de lâche",["FRAISIA","PINO"],SALON,
 "close-up of Fraisia furious, glaring at Pino on her side, lips parted, Pino blurred, mouth closed.",
 "a quick push-in on her face","Fraisia turns on Pino, furious, finger pointed at him, far from her mouth.",
 ("FRAISIA","the strawberry woman in the ivory blazer","Espèce de lâche ! Tu m'avais promis une villa, et t'as même pas de voiture !","furious, shrill, disgusted, loud and clear")),
("C11","Fraisia supplie",["FRAISIA"],SALON,
 "medium close-up: Fraisia on her knees by the sofa, mascara running, hands joined at chest level (never near her mouth), looking up, lips parted.",
 "a slow push-in on her face, her mouth always in frame","Fraisia begs, crying, hands joined at her chest.",
 ("FRAISIA","the strawberry woman in the ivory blazer","Mon amour... c'est moi, ta femme ! Tu vas pas me laisser comme ça, quand même ?","crying, begging, fake sweet, loud and clear")),
("C12","Coco ramasse ses affaires",["COCO_AFTER"],SALON,
 "medium close-up: Coco standing by the sofa, holding a small brown leather bag low at his hip, his face and mouth well lit, looking down at her, calm, never smiles, lips slightly parted.",
 "a very slow push-in on his face, his mouth always in frame","Coco stands still, bag low at his hip, looks down at her, calm, he never smiles.",
 ("COCO","the coconut man in the cream-white suit","Le premier jour, tu m'as dit de ramasser mes poils. Moi, je ramasse mes affaires.","calm, cold, every word weighs, loud and clear")),
("C13","Adieu",["COCO_AFTER"],PORTE,
 "medium shot: Coco in the open doorway, turning back one last time, his leather bag in hand, sad but free, soft smile, his face and mouth well lit by the warm light of the room, lips slightly parted.",
 "a slow push-in on his face, his mouth always in frame","Coco stands still in the doorway, looking back at her one last time, sad but at peace, soft smile.",
 ("COCO","the coconut man in the cream-white suit","Je voulais juste qu'on m'aime pour moi. Pas pour mon argent. Adieu, chou.","gentle, sad, at peace, loud and clear")),
("C14","FIN — Fraisia seule",["FRAISIA"],SALON,
 "medium shot: Fraisia alone on the worn orange sofa covered in coconut fibers, mascara running, holding a handful of coconut fibers low on her lap, far from her mouth, lips parted, the room empty.",
 "a slow pull-back, her face and mouth always visible","Fraisia looks at the coconut fibers on her lap, crying; her hands stay on her lap.",
 ("FRAISIA","the strawberry woman in the ivory blazer","Il est parti... Et il m'a laissé quoi ? Ses poils... et douze euros.","broken, crying, bitter, loud and clear")),
]
o=[]; w=o.append
w("# LE COCO QU'ELLE A JETÉ — Partie 3 FINALE « Les 12 euros » — prompts Grok\n")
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
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\nOnly {k} speaks ({pos}). {shut}\n{k}'s voice: {VS[k]}, {dl}, pronounces every word distinctly, the sentence lasts about 5 seconds.{mouth}\nAt the very first frame, {k} says once, in French: \"{l}\"\nThen silence, mouth closed, until the end. No other words.\nSound: voice only, recorded dry in a silent studio. Total silence behind the voice: no music, no hum, no drone, no room tone, no ambience, no sound effects. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
print(len(clips),"clips")
