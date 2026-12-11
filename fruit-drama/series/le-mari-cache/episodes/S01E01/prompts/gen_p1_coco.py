# Partie 1 « Le +1 » — d'après le doc de l'utilisateur « Le coco qu'elle a jeté »
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, crisp sharp focus, high resolution, highly detailed textures, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_BEFORE":"round brown hairy coconut head, wild messy coconut fibers like a lion mane, thick scruffy beard, tired kind blue eyes, sad half-smile, big burly powerful body gone soft, thick arms, broad chest, hairy dad belly, brown coconut-fiber texture skin, stained white tank top, old baggy grey sweatpants, barefoot, slouched shoulders",
"FRAISIA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, strawberry leaves styled into a long high sleek ponytail, gold hoop earrings, slim glamorous body with red strawberry skin, cropped ivory blazer over a red satin blouse buttoned up high and fully tucked in, elegant and covered, high-waisted ivory trousers, red stiletto heels, gold bracelets",
"PRUNEAU":"glossy oval dark plum-purple prune head, deep wrinkles across the whole fruit, face carved into the prune, small round tortoiseshell glasses, neat white goatee, kind eyes with a sly glint, short slightly hunched body with purple prune skin, navy double-breasted suit, burgundy bow tie, white pocket square, black polished shoes, wooden cane with a silver handle"}
POS={"COCO_BEFORE":"COCO BEFORE, the 1st from the left","FRAISIA":"FRAISIA, the 3rd from the left","PRUNEAU":"MR PRUNEAU, the 5th from the left"}
ACT={"COCO_BEFORE":"slouched posture, avoids eye contact, scratches his beard shyly, soft gentle movements",
"COCO_DECIDE":"stands perfectly straight, slow controlled movements, steady intense gaze, subtle half-smile, never rushes",
"FRAISIA":"sassy diva body language, rolls her eyes, hand on hip, sharp quick head movements"}
V={"COCO":"big man around thirty-five, deep warm bass voice, calm, clear and well articulated, every syllable pronounced distinctly, normal speaking speed",
"FRAISIA":"young woman around thirty, high-pitched shrill nasal voice, very fast and sharp, contemptuous spoiled diva, clicks her tongue",
"PINO":"young man around twenty-eight, nasal drawling lazy voice, smug, stretches his vowels, snickers through his nose",
"PRUNEAU":"very old man around seventy-five, thin trembling raspy voice, very slow, almost whispering, very polite"}
SALON="small cluttered living room, worn orange sofa covered in coconut fibers and crumbs, coffee table with plain chip bags with no writing, fridge with old photos and magnets visible through an open kitchen, warm late afternoon light"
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
 [("COCO","the big hairy coconut","Ah ouais ? Le fondateur ?","calm, intrigued; fondateur is pronounced fon-da-teur")],
 "a crunch, then silence",["COCO_BEFORE"]),
("C03","Coco demande",["COCO_BEFORE","FRAISIA"],SALON,
 "medium two-shot from the waist up. On the left, Coco standing up from the sofa, hopeful, hands together, facing Fraisia. On the right, Fraisia in three-quarter view, arms crossed, one eyebrow raised.",
 "a slow sideways tracking shot","Coco steps toward her hopefully; Fraisia looks him up and down, mouth closed, disgusted.",
 [("COCO","on the left, the big hairy coconut","Je peux venir avec toi ?","hopeful, shy")],
 "quiet room",["COCO_BEFORE","FRAISIA"]),
("C03b","Fraisia l'humilie (variante x2)",["FRAISIA","COCO_BEFORE"],SALON,
 "close-up of Fraisia from the chest up in three-quarter view, laughing cruelly, a hand in front of her mouth; Coco blurred in the background on the left.",
 "a fast push-in on Fraisia's face","Fraisia bursts out laughing, then her face turns cold and disgusted.",
 [("FRAISIA","the strawberry woman in the front","Toi ? Avec ta tête de serpillière ? Jamais.","cruel laugh, then ice cold")],
 "a cruel laugh",["FRAISIA"]),
("C03c","réaction muette de Coco",["COCO_BEFORE"],SALON,
 "close-up of Coco's face in three-quarter view, his hopeful smile dying, eyes dropping, one hand scratching his scruffy beard.",
 "a very slow push-in on his eyes","Coco's smile fades, he lowers his eyes, hurt.",
 [],"a sad soft piano note",["COCO_BEFORE"]),
("C04","le piège",["FRAISIA","COCO_BEFORE"],SALON,
 "medium shot, slightly high angle over the coffee table: on the left, Fraisia leaning down, slapping a single sheet of paper and a pen down in front of Coco, impatient; on the right, Coco on the sofa looking at the paper. The paper shows only faint grey blurred lines, no readable text.",
 "a slow push-in toward the paper and the pen","Fraisia taps the paper impatiently with her finger; Coco picks up the pen, mouth closed.",
 [("FRAISIA","on the left, the strawberry woman","Signe là. C'est pour l'assurance. Magne-toi.","impatient, fast, fake casual")],
 "a finger tapping on paper",["FRAISIA","COCO_BEFORE"]),
("C04b","Coco signe",["COCO_BEFORE"],SALON,
 "close-up of Coco's big hairy hand holding a pen over a sheet of paper on the coffee table, his face in soft focus above, trusting smile. The paper shows only faint grey blurred lines, no readable text.",
 "a slow push-in toward the pen","Coco signs quickly without reading, with a gentle smile.",
 [("COCO","the big hairy coconut","Tout ce que tu veux, chou.","trusting, gentle, slow")],
 "a pen scratching on paper",["COCO_BEFORE"]),
("C05","Fraisia part",["FRAISIA","COCO_BEFORE"],SALON+", the front door half open",
 "wide shot from behind the sofa: in the background, Fraisia at the front door with her handbag, pointing back at Coco; in the foreground, her phone lying flat on the coffee table, screen down; the back of Coco's hairy head on the right.",
 "a slow push-in toward the phone on the table","Fraisia points at him, turns and walks out the door; the door slams; the phone on the table vibrates and glows softly.",
 [("FRAISIA","the strawberry woman at the door","Toi, tu bouges pas. Et ramasse tes poils, crado.","cold, contemptuous order")],
 "high heels, a door slamming, a phone vibrating",["FRAISIA"]),
("C06","la notification",["COCO_BEFORE"],SALON,
 "close-up of Coco on the sofa holding Fraisia's phone, the screen facing him and away from the camera, its glow lighting his face, his smile dying.",
 "a very slow push-in on his face","Coco reads the screen; his smile slowly disappears, his eyes fill with tears.",
 [("COCO","the big hairy coconut","Son plus un... c'est Pino ?","whispering, heartbroken")],
 "a single piano note",["COCO_BEFORE"]),
("C07","la photo",["COCO_BEFORE"],"the small kitchen next to the living room, warm late afternoon light, the fridge covered with old photos and magnets",
 "medium close-up: Coco standing in front of the fridge, touching an old photo with one finger: the photo shows a young Coco and a young Fraisia smiling in front of a small garage full of plain juice crates with no writing.",
 "a slow push-in toward the photo","Coco gently touches the photo, a tear rolls down his hairy cheek.",
 [("COCO","the big hairy coconut","J'ai tout caché... pour qu'elle m'aime pour moi.","soft, sad, slow")],
 "fridge hum",["COCO_BEFORE"]),
("C08","Pruneau appelle",["COCO_BEFORE"],"the small kitchen next to the living room, warm late afternoon light",
 "medium close-up: Coco holding his own phone to his ear, the screen not visible, surprised, his mouth closed.",
 "a slow push-in on his face","Coco listens without speaking, his mouth stays closed; a very old man's voice comes out of the phone speaker, slightly tinny.",
 [("PRUNEAU","a voice coming out of the phone speaker, Coco does not speak","Monsieur, ce soir, on garde votre nom secret ?","respectful, slow")],
 "a phone ringtone at the very start, then phone speaker sound",["COCO_BEFORE"]),
("C09","la décision",["COCO_BEFORE"],SALON,
 "low-angle medium shot: Coco standing up straight in the middle of the living room, the phone at his ear, coconut fibers flying off his shoulders, determined eyes.",
 "a slow low-angle push-in","Coco shakes the fibers off his shoulders and straightens up, his face becomes hard and determined.",
 [("COCO","the big hairy coconut","Non. Ce soir... je monte sur scène.","calm, firm, every word weighs")],
 "a rising beat",["COCO_DECIDE"]),
("C10","CLIFFHANGER (variante x2)",["COCO_BEFORE"],SDB,
 "medium shot from behind: Coco in front of the foggy mirror holding an electric trimmer, only his dark silhouette visible in the foggy mirror, warm backlight, fibers falling into the sink.",
 "a slow push-in toward the mirror","the trimmer buzzes, tufts of coconut fibers fall into the sink; his silhouette in the foggy mirror becomes sharper.",
 [("COCO","the coconut","Elle voulait un coco propre ? Elle va être servie.","low, cold, a small smile in the voice")],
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
    if dia:
        k,pos,l,dl=dia[0]
        others=[r for r in refs if not r.startswith(k)]
        PR={"COCO_BEFORE":("Coco","his"),"FRAISIA":("Fraisia","her"),"PRUNEAU":("Mr Pruneau","his")}
        shut=" ".join(f"{PR[r][0]} does not speak, {PR[r][1]} mouth stays closed the whole time." for r in others)
        dial=(f"DIALOGUE: only ONE character speaks in this clip: {k} ({pos}). {shut} "
              f"Voice of {k}: {V[k]}; this voice is very different from every other character of the series. "
              f"Starting at the very first frame, no silence before, {k} says exactly these words, once, clearly articulated, {dl}: \"{l}\" "
              f"Then {k} stops talking completely: silent, mouth closed, only breathing and facial expression until the end of the clip. Nothing before, nothing after, no other words, no improvised words, never repeats the line. Perfect French pronunciation, real human voice acting like a French-dubbed animated movie, natural breathing, real emotion, never robotic, lips perfectly synced." + (" His mouth is clearly visible through his beard, his lips open and close clearly on every syllable." if k=="COCO" else ""))
    else:
        dial="No dialogue, no words, only breathing and the sound below."
    acting=" ".join(ACT[a]+"." for a in acts)
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\n{STYLE}.\nThe first frame is exactly the start image: same framing, same characters, same places, same lighting.\nCAMERA: {cam}. Only this one camera movement, no cuts.\nThe same characters the whole time, exactly as in the image, they keep their fruit heads, no morphing. Nobody looks at the camera.\nACTION: {action}\n{dial}\nSOUND: only the spoken voice. No sound effects, no ambience, no background noise, no music: total silence around the voice. No subtitles, no readable text anywhere.\nACTING: {acting}\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
