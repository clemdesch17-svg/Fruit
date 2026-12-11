# Partie 1 « Le +1 » — d'après le doc de l'utilisateur « Le coco qu'elle a jeté »
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, crisp sharp focus, high resolution, highly detailed textures, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_BEFORE":"round brown hairy coconut head, wild messy coconut fibers like a lion mane, thick scruffy beard, tired kind blue eyes, sad half-smile, big burly powerful body gone soft, thick arms, broad chest, hairy dad belly, brown coconut-fiber texture skin, stained white tank top, old baggy grey sweatpants, barefoot, slouched shoulders",
"FRAISIA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, a long high sleek ponytail made of bright GREEN strawberry leaves (green hair, never red hair), gold hoop earrings, slim glamorous body with red strawberry skin, cropped ivory blazer over a red satin blouse buttoned up high and fully tucked in, elegant and covered, high-waisted ivory trousers, red stiletto heels, gold bracelets",
"PRUNEAU":"glossy oval dark plum-purple prune head, deep wrinkles across the whole fruit, face carved into the prune, small round tortoiseshell glasses, neat white goatee, kind eyes with a sly glint, short slightly hunched body with purple prune skin, navy double-breasted suit, burgundy bow tie, white pocket square, black polished shoes, wooden cane with a silver handle"}
POS={"COCO_BEFORE":"COCO BEFORE, the 1st from the left","FRAISIA":"FRAISIA, the 3rd from the left","PRUNEAU":"MR PRUNEAU, the 5th from the left"}
ACT={"COCO_BEFORE":"slouched posture, avoids eye contact, scratches his beard shyly, soft gentle movements",
"COCO_DECIDE":"stands perfectly straight, slow controlled movements, steady intense gaze, subtle half-smile, never rushes",
"FRAISIA":"sassy diva body language, rolls her eyes, hand on hip, sharp quick head movements"}
V={"COCO":"big man around thirty-five, deep warm bass voice, calm, clear and well articulated, every syllable pronounced distinctly, normal speaking speed",
"FRAISIA":"young woman around thirty, high-pitched shrill nasal voice, very fast and sharp, contemptuous spoiled diva, clicks her tongue",
"PINO":"young man around twenty-eight, nasal drawling lazy voice, smug, stretches his vowels, snickers through his nose",
"PRUNEAU":"very old man around seventy-five, thin trembling raspy voice, very slow, almost whispering, very polite"}
SALON="small cluttered living room, worn orange sofa covered in coconut fibers and crumbs, coffee table covered in crumbs, fridge with old photos and magnets visible through an open kitchen, warm late afternoon light"
SDB="small bathroom, foggy mirror above the sink, warm light, white tiles"
NOTXT="No text, no letters, no numbers, no logos, no watermark anywhere in the image; any phone screen is facing away from the camera or shows only a soft glow."
IMG_C01="(image déjà validée : assets/depart_C01.jpg)"
clips=[
("C01","HOOK — Fraisia parle",["FRAISIA","COCO_BEFORE"],SALON,IMG_C01,
 "a fast push-in toward Fraisia's face","Fraisia, on the left, furious, shakes her pointing finger at Coco and at the fibers all over the sofa, her other hand on her hip. Coco, on the right, stays slumped on the sofa, mouth closed, eyebrows up, embarrassed.",
 [("FRAISIA","on the left, the strawberry woman pointing her finger","Lève-toi, gros tas ! Tu perds tes poils partout !","screaming, disgusted")],
 "a chip bag crinkling, quiet room",["FRAISIA","COCO_BEFORE"]),
("C01b","Coco répond (même image que C01, aucune nouvelle image)",["FRAISIA","COCO_BEFORE"],SALON,IMG_C01,
 "a slow push-in toward Coco's face","Coco, on the right, scratches his beard and answers with a lazy shy smile while fibers fall from his arm. Fraisia, on the left, keeps pointing, her mouth closed, rolling her eyes.",
 [("COCO","on the right, the big hairy coconut on the sofa","Relax, chou... c'est la saison de la mue.","lazy, joking softly")],
 "a few fibers falling, quiet room",["COCO_BEFORE"]),
("C02","Fraisia annonce le gala",["FRAISIA"],SALON+", a wall mirror near the door",
 "medium close-up of Fraisia from the chest up in front of the wall mirror, putting on her second gold hoop earring, proud arrogant smile, her reflection in the mirror.",
 "a slow push-in on Fraisia","Fraisia puts on her earring and admires herself in the mirror, chin up.",
 [("FRAISIA","the strawberry woman at the mirror","Ce soir, gala Pulpéa. Le fondateur se montre enfin.","arrogant, excited; Pulpéa is pronounced pul-pé-a")],
 "soft room ambience",["FRAISIA"]),
("C02b","Coco réagit",["COCO_BEFORE"],SALON,
 "close-up of Coco on the orange sofa in three-quarter view, sitting up suddenly, a strange intense look in his blue eyes, chip crumbs in his beard.",
 "a very slow push-in on his eyes","Coco stops chewing and sits up, intrigued, a strange little smile.",
 [("COCO","the big hairy coconut","Ah ouais ? Le boss ? Et tu crois qu'il est comment, ce boss-là ?","calm, intrigued")],
 "a crunch, then silence",["COCO_BEFORE"]),
("C03","Coco demande",["COCO_BEFORE","FRAISIA"],SALON,
 "medium two-shot from the waist up, both characters fully inside the frame with space around them, both in three-quarter view. On the left, Coco standing next to the sofa, hopeful, hands together, facing Fraisia. On the right, Fraisia, arms crossed, one eyebrow raised, disgusted.",
 "a slow sideways tracking shot","Coco steps toward her hopefully; Fraisia looks him up and down, mouth closed, disgusted.",
 [("COCO","on the left, the big hairy coconut","Je peux venir avec toi ce soir ? Je mets ma belle chemise, promis.","hopeful, shy")],
 "quiet room",["COCO_BEFORE","FRAISIA"]),
("C03b","Fraisia l'humilie (variante x2)",["FRAISIA","COCO_BEFORE"],SALON,
 "close-up of Fraisia from the chest up in three-quarter view, laughing cruelly, a hand in front of her mouth; Coco blurred in the background on the left.",
 "a fast push-in on Fraisia's face","Fraisia bursts out laughing, then her face turns cold and disgusted.",
 [("FRAISIA","the strawberry woman in the front","Toi ? Avec ta tête de serpillière et ton gros bide ? Jamais de la vie !","cruel laugh, then ice cold")],
 "a cruel laugh",["FRAISIA"]),
("C03c","réaction de Coco",["COCO_BEFORE"],SALON,
 "close-up of Coco's face in three-quarter view, his hopeful smile dying, eyes dropping, one hand scratching his scruffy beard.",
 "a very slow push-in on his eyes","Coco's smile fades, he lowers his eyes, hurt.",
 [("COCO","the big hairy coconut","Ok... pas grave, chou. Je t'attendrai ici, comme d'habitude.","whispering, hurt")],"",["COCO_BEFORE"]),
("C04","le piège",["FRAISIA","COCO_BEFORE"],SALON,
 "medium shot, slightly high angle over the coffee table: on the left, Fraisia leaning down, slapping a single sheet of paper and a pen down in front of Coco, impatient; on the right, Coco on the sofa looking at the paper. The paper shows only faint grey blurred lines, no readable text.",
 "a slow push-in toward the paper and the pen","Fraisia taps the paper impatiently with her finger; Coco picks up the pen, mouth closed.",
 [("FRAISIA","on the left, the strawberry woman","Signe ici. C'est juste pour l'assurance de la voiture. Allez, vite, je suis pressée !","impatient, fake casual")],
 "a finger tapping on paper",["FRAISIA","COCO_BEFORE"]),
("C04b","Coco signe",["COCO_BEFORE"],SALON,
 "close-up of Coco's big hairy hand holding a pen over a sheet of paper on the coffee table, his face in soft focus above, trusting smile. The paper shows only faint grey blurred lines, no readable text.",
 "a slow push-in toward the pen","Coco signs quickly without reading, with a gentle smile.",
 [("COCO","the big hairy coconut","Tout ce que tu veux, chou. De toute façon, je lis jamais ces trucs.","trusting, gentle, slow")],
 "a pen scratching on paper",["COCO_BEFORE"]),
("C05","Fraisia part",["FRAISIA","COCO_BEFORE"],SALON+", the front door half open",
 "wide shot from behind the sofa: in the background, Fraisia at the front door with her handbag, pointing back at Coco; in the foreground, her phone lying flat on the coffee table, screen down; the back of Coco's hairy head on the right.",
 "a slow push-in toward the phone on the table","Fraisia points at him, turns and walks out the door; the door closes behind her; the phone on the table lights up softly.",
 [("FRAISIA","the strawberry woman at the door","Toi, tu bouges pas d'ici. Et ramasse tes poils avant que je rentre, crado !","cold, contemptuous order")],
 "high heels, a door slamming, a phone vibrating",["FRAISIA"]),
("C06","la notification",["COCO_BEFORE"],SALON,
 "close-up of Coco on the sofa holding Fraisia's phone, the screen facing him and away from the camera, its glow lighting his face, his smile dying.",
 "a very slow push-in on his face","Coco reads the screen; from the very first frame his face falls, shocked and sad, he never smiles; his eyes fill with tears.",
 [("COCO","the big hairy coconut","Elle va au gala avec Pino ? Et moi, je reste ici comme un idiot...","shocked and hurt, heartbroken, never smiles")],
 "a single piano note",["COCO_BEFORE"]),
("C07","la photo",["COCO_BEFORE"],"the small kitchen next to the living room, warm late afternoon light, the fridge covered with old photos and magnets",
 "medium close-up: Coco standing in front of the fridge, touching an old photo with one finger: the photo shows a young Coco and a young Fraisia smiling in front of a small garage full of plain juice crates with no writing; young Fraisia appears only small inside the photo, the real Coco is the only character in the scene; Coco's face and mouth are clearly visible.",
 "a slow push-in on Coco's face, the photo stays visible beside him","Coco gently touches the photo, sad, he never smiles; a tear rolls down his hairy cheek.",
 [("COCO","the big hairy coconut","Douze ans que je cache tout... juste pour qu'elle m'aime pour moi.","soft, sad, slow")],
 "fridge hum",["COCO_BEFORE"]),
("C08","Pruneau appelle",["PRUNEAU"],"an elegant dark wood office at dusk, big window over the city lights, a few plain wooden juice crates with no writing, warm desk lamp",
 "medium close-up: Mr Pruneau standing by the window, holding an old-fashioned phone to his ear, a sly little smile, his face and mouth clearly visible.",
 "a slow push-in on his face","Mr Pruneau speaks into the phone with respect, leaning slightly on his cane, a sly little smile.",
 [("PRUNEAU","the old prune man","Monsieur, c'est le grand soir. On garde votre nom secret, comme toujours ?","respectful, slow")],
 "",["PRUNEAU"]),
("C09","la décision",["COCO_BEFORE"],SALON,
 "low-angle medium shot: Coco standing up straight in the middle of the living room, the phone at his ear, determined eyes, his face and mouth clearly visible.",
 "a slow low-angle push-in","Coco straightens up slowly, his face becomes hard and determined. His wild hair and thick beard stay exactly the same the whole time: no hair falls, no hair flies, his head does not change.",
 [("COCO","the big hairy coconut","Non. Fini de me cacher. Ce soir, tout le monde va savoir qui je suis.","calm, firm, every word weighs")],
 "a rising beat",["COCO_DECIDE"]),
("C10","CLIFFHANGER (variante x2)",["COCO_BEFORE"],SDB,
 "medium shot from behind: Coco in front of the foggy mirror holding an electric trimmer, only his dark silhouette visible in the foggy mirror, warm backlight, fibers falling into the sink.",
 "a slow push-in toward the mirror","he runs the electric trimmer over his head, tufts of coconut fibers fall into the sink; his blurred reflection in the foggy mirror speaks, his face stays hidden in the fog, only a dark silhouette.",
 [("COCO","the coconut","Elle voulait un coco propre ? Très bien. Ce soir... elle va être servie.","low, cold, a small smile in the voice")],
 "an electric trimmer buzzing, then a deep boom",["COCO_DECIDE"]),
]
o=[]; w=o.append
w("# LE COCO QU'ELLE A JETÉ — Partie 1 « Le +1 » — prompts Grok (méthode V3)\n")
w("Source : ton doc. **Joins à chaque image :** la planche casting validée (image1). Grok Image 9:16 → tu m'envoies l'image → Grok Imagine **6 s**. Fichiers `C01.mp4`… (variante `C01b.mp4`). Incrustés au montage : notification « Pino 🍍 : ton +1 est confirmé 😘 », nom « Pruneau », sous-titres, carte « PARTIE 1 ».\n")
for cid,label,refs,dec,shot,cam,action,dia,sound,acts in clips:
    validated = shot.startswith('(image')
    use=", ".join(f"{POS[k]}" for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    if validated:
        w(f"## {cid}{' — '+label if label else ''}\n**IMAGE :** {shot}\n")
    else:
      w(f"## {cid}{' — '+label if label else ''}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (five characters in a row). Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet: same face, same fruit head, same body, same colors, same outfit. This scene belongs to the same story as the previous scenes. {STYLE}. {chars} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    PR={"COCO_BEFORE":("Coco","his"),"FRAISIA":("Fraisia","her"),"PRUNEAU":("Mr Pruneau","his")}
    VS={"COCO":"deep, warm, clear, well articulated","FRAISIA":"high-pitched, nasal, mean, clear diction, normal speed","PINO":"nasal, lazy, smug","PRUNEAU":"very old, thin, trembling, polite"}
    if dia:
        k,pos,l,dl=dia[0]
        dl=dl.split(';')[0]
        others=[r for r in refs if not r.startswith(k)]
        shut=" ".join(f"{PR[r][0]} keeps {PR[r][1]} mouth closed." for r in others)
        mouth=" His lips move clearly through his beard." if k=="COCO" and cid!="C10" else ""
        dial=(f"Only {k} speaks ({pos}). {shut}\n"
              f"{k}'s voice: {VS[k]}, {dl}, pronounces every word distinctly, the sentence lasts about 5 seconds.{mouth}\n"
              f"At the very first frame, {k} says once, in French: \"{l}\"\n"
              f"Then silence, mouth closed, until the end. No other words.")
    else:
        dial="Nobody speaks."
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\nPixar-style 3D animation, vertical 9:16, sharp, high detail.\nStart exactly on the start image. Camera: {cam}. No cuts.\nSame characters, no morphing, nobody looks at the camera.\nAction: {action}\n{dial}\nSound: voice only. No music, no sound effects, no background noise. No subtitles, no text.\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
