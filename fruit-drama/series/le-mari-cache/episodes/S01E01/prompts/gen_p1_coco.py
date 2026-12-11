# Partie 1 « Le +1 » — d'après le doc de l'utilisateur « Le coco qu'elle a jeté »
STYLE="Pixar-style 3D animation, ultra detailed, cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, vertical 9:16"
PERSO="premium stylized 3D animated movie character, Pixar / DreamWorks quality with street swagger, big fruit head with a face carved into it on a stylized athletic humanoid body, the fruit's skin color and texture cover the whole body, arms and hands"
C={"COCO_BEFORE":"round brown hairy coconut head, wild messy coconut fibers like a lion mane, thick scruffy beard, tired kind blue eyes, sad half-smile, big burly powerful body gone soft, thick arms, broad chest, hairy dad belly, brown coconut-fiber texture skin, stained white tank top, old baggy grey sweatpants, barefoot, slouched shoulders",
"FRAISIA":"glossy bright red strawberry head with golden seeds, big hazel eyes with long lashes, glossy red lips, strawberry leaves styled into a long high sleek ponytail, gold hoop earrings, slim glamorous body with red strawberry skin, cropped ivory blazer over a red satin blouse fully tucked in, high-waisted ivory trousers, red stiletto heels, gold bracelets",
"PRUNEAU":"glossy oval dark plum-purple prune head, deep wrinkles across the whole fruit, face carved into the prune, small round tortoiseshell glasses, neat white goatee, kind eyes with a sly glint, short slightly hunched body with purple prune skin, navy double-breasted suit, burgundy bow tie, white pocket square, black polished shoes, wooden cane with a silver handle"}
POS={"COCO_BEFORE":"COCO BEFORE, the 1st from the left","FRAISIA":"FRAISIA, the 3rd from the left","PRUNEAU":"MR PRUNEAU, the 5th from the left"}
ACT={"COCO_BEFORE":"slouched posture, avoids eye contact, scratches his beard shyly, soft gentle movements",
"COCO_DECIDE":"stands perfectly straight, slow controlled movements, steady intense gaze, subtle half-smile, never rushes",
"FRAISIA":"sassy diva body language, rolls her eyes, hand on hip, sharp quick head movements"}
V={"COCO":"man around thirty-five, deep warm soft voice, slow","FRAISIA":"woman around thirty, high quick sharp voice, sarcastic","PRUNEAU":"old man around seventy, trembling calm voice, respectful"}
SALON="small cluttered living room, worn orange sofa covered in coconut fibers and crumbs, coffee table with plain chip bags with no writing, fridge with old photos and magnets visible through an open kitchen, warm late afternoon light"
SDB="small bathroom, foggy mirror above the sink, warm light, white tiles"
NOTXT="No text, no letters, no numbers, no logos, no watermark anywhere in the image; any phone screen is facing away from the camera or shows only a soft glow."
clips=[
("C01","hook",["FRAISIA","COCO_BEFORE"],SALON,
 "medium two-shot at eye level, framed from the knees up. In the foreground on the left, Fraisia in three-quarter view vacuuming coconut fibers off the sofa with a plain cordless vacuum cleaner, annoyed face. On the right, Coco slumped on the orange sofa, a plain chip bag with no writing on his belly, coconut fibers falling from him, shy guilty smile.",
 "a slow push-in toward the sofa","Fraisia vacuums the fibers right next to Coco, angry; Coco shrugs with a shy smile.",
 [("FRAISIA","on the left, the strawberry woman with the vacuum","Tes poils sont partout, même dans mon café !","exasperated, shouting over the vacuum"),("COCO","on the right, the hairy coconut on the sofa","C'est la saison de la mue, chou.","calm, a little joke")],
 "vacuum cleaner noise, crunching chips",["FRAISIA","COCO_BEFORE"]),
("C02","",["FRAISIA","COCO_BEFORE"],SALON+", a wall mirror near the door",
 "medium shot: in the foreground on the left, Fraisia in front of the wall mirror putting on her gold hoop earrings, proud dreamy smile, her reflection in the mirror; in the background on the right, Coco on the sofa sitting up, suddenly attentive.",
 "a slow rack focus from Fraisia to Coco","Fraisia puts on her second earring and admires herself; Coco slowly sits up straight, intrigued.",
 [("FRAISIA","the strawberry woman at the mirror","Ce soir, gala Pulpéa. Le fondateur se montre enfin.","excited, proud"),("COCO","the hairy coconut on the sofa","Ah... le fondateur ?","quiet, strange look")],
 "soft room ambience",["FRAISIA","COCO_BEFORE"]),
("C03","",["COCO_BEFORE","FRAISIA"],SALON,
 "medium two-shot from the waist up. On the left, Coco standing up from the sofa, hopeful, hands together. On the right, Fraisia turning toward him, half laughing, half disgusted.",
 "a slow sideways tracking shot","Coco steps toward her hopefully; Fraisia bursts out laughing and backs away from him.",
 [("COCO","on the left, the hairy coconut","Je peux venir avec toi ?","hopeful, gentle"),("FRAISIA","on the right, the strawberry woman","Toi ? Avec ta coque râpée ? Jamais.","mocking laugh then cold")],
 "a mocking laugh",["COCO_BEFORE","FRAISIA"]),
("C03b","réaction (option, +6 s de durée)",["COCO_BEFORE"],SALON,
 "close-up of Coco's face in three-quarter view, his hopeful smile slowly dying, eyes dropping, one hand scratching his scruffy beard.",
 "a very slow push-in on his eyes","Coco's smile fades, he lowers his eyes and scratches his beard, hurt.",
 [],"a sad soft piano note",["COCO_BEFORE"]),
("C04","le piège",["FRAISIA","COCO_BEFORE"],SALON,
 "medium shot, slightly high angle over the coffee table: on the left, Fraisia leaning down, sliding a single sheet of paper and a pen toward Coco, sweet fake smile; on the right, Coco on the sofa taking the pen. The paper shows only faint grey blurred lines, no readable text.",
 "a slow push-in toward the paper and the pen","Coco signs the paper quickly without reading it; Fraisia's smile becomes sly.",
 [("FRAISIA","the strawberry woman","Signe là, c'est pour l'assurance de la voiture.","sweet, too sweet, fast"),("COCO","the hairy coconut","Tout ce que tu veux.","trusting, gentle")],
 "a pen scratching on paper",["FRAISIA","COCO_BEFORE"]),
("C05","",["FRAISIA","COCO_BEFORE"],SALON+", the front door half open",
 "wide shot from the sofa: in the background, Fraisia at the front door with her handbag, pointing at the vacuum cleaner; in the foreground on the coffee table, her phone lying flat, screen down; Coco on the sofa on the right, from behind.",
 "a slow push-in toward the phone on the table","Fraisia points at the vacuum, turns and walks out the door; the door slams; the phone on the table vibrates and glows softly.",
 [("FRAISIA","the strawberry woman at the door","Toi, tu restes. Et tu passes l'aspirateur.","cold order")],
 "high heels, a door slamming, a phone vibrating",["FRAISIA"]),
("C06","",["COCO_BEFORE"],SALON,
 "close-up of Coco on the sofa holding Fraisia's phone, the screen facing him and away from the camera, its glow lighting his face, his smile dying.",
 "a very slow push-in on his face","Coco reads the screen; his smile slowly disappears, his eyes fill with tears.",
 [("COCO","the hairy coconut","Son plus un... c'est Pino ?","whispering, heartbroken")],
 "a single piano note",["COCO_BEFORE"]),
("C07","",["COCO_BEFORE"],"the small kitchen next to the living room, warm late afternoon light, the fridge covered with old photos and magnets",
 "medium close-up: Coco standing in front of the fridge, touching an old photo with one finger: the photo shows a young Coco and a young Fraisia smiling in front of a small garage full of plain juice crates with no writing.",
 "a slow push-in toward the photo","Coco gently touches the photo, a tear rolls down his hairy cheek.",
 [("COCO","the hairy coconut","J'ai tout caché... pour être aimé pour moi.","soft, sad, slow")],
 "sad soft music-free ambience, fridge hum",["COCO_BEFORE"]),
("C08","",["COCO_BEFORE"],"the small kitchen next to the living room, warm late afternoon light",
 "medium close-up: Coco holding his own ringing phone to his ear, the screen not visible, surprised, a little nervous.",
 "a slow push-in on his face","Coco listens to the phone; a respectful old man's voice comes out of the phone speaker, slightly tinny.",
 [("PRUNEAU","a voice coming out of the phone speaker","Monsieur, ce soir, on garde votre nom secret ?","respectful, slow")],
 "a phone ringtone at the very start, then phone speaker sound",["COCO_BEFORE"]),
("C09","",["COCO_BEFORE"],SALON,
 "low-angle medium shot: Coco standing up straight in the middle of the living room, the phone at his ear, coconut fibers flying off his shoulders, determined eyes.",
 "a slow low-angle push-in","Coco shakes the fibers off his shoulders and straightens up, his face becomes hard and determined.",
 [("COCO","the hairy coconut","Non, Pruneau. Ce soir, je monte sur scène.","calm, firm, every word weighs")],
 "a rising beat",["COCO_DECIDE"]),
("C10","cliffhanger",["COCO_BEFORE"],SDB,
 "medium shot from behind: Coco in front of the foggy mirror holding an electric trimmer, only his dark silhouette visible in the foggy mirror, warm backlight, fibers falling into the sink.",
 "a slow push-in toward the mirror","the trimmer buzzes, tufts of coconut fibers fall into the sink; his silhouette in the foggy mirror becomes sharper.",
 [("COCO","the coconut","Elle voulait un coco propre ? Elle va être servie.","low, determined, a small smile in the voice")],
 "an electric trimmer buzzing, then a deep boom",["COCO_DECIDE"]),
]
o=[]; w=o.append
w("# LE COCO QU'ELLE A JETÉ — Partie 1 « Le +1 » — prompts Grok (méthode V3)\n")
w("Source : ton doc. **Joins à chaque image :** la planche casting validée (image1). Grok Image 9:16 → tu m'envoies l'image → Grok Imagine **6 s**. Fichiers `C01.mp4`… (variante `C01b.mp4`). Incrustés au montage : notification « Pino 🍍 : ton +1 est confirmé 😘 », nom « Pruneau », sous-titres, carte « PARTIE 1 ».\n")
for cid,label,refs,dec,shot,cam,action,dia,sound,acts in clips:
    use=", ".join(f"{POS[k]}" for k in refs)
    chars=" ".join(f"{POS[k].split(',')[0]}: {PERSO}, {C[k]}." for k in refs)
    w(f"## {cid}{' — '+label if label else ''}\n**IMAGE (Grok Image, 9:16) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference image: image1 = the CASTING SHEET (five characters in a row). Use only: {use} on the sheet. Do not show the other characters of the sheet. Keep every character exactly as on the sheet: same face, same fruit head, same body, same colors, same outfit. This scene belongs to the same story as the previous scenes. {STYLE}. {chars} SHOT: {shot} Setting: {dec}. Nobody looks at the camera. {NOTXT}\n```\n")
    if dia:
        lines=" Then ".join(f"{k} ({pos}), {V[k]}, {dl}: \"{l}\"" for k,pos,l,dl in dia)
        dial=f"DIALOGUE, the talking starts at the very first frame, no silence before: {lines} All in French, real human voice acting like a French-dubbed animated movie, natural breathing, real emotion, never robotic. Only these lines, no other words."
    else:
        dial="No dialogue, no words, only breathing and the sound below."
    acting=" ".join(ACT[a]+"." for a in acts)
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\n{STYLE}.\nThe first frame is exactly the start image: same framing, same characters, same places, same lighting.\nCAMERA: {cam}. Only this one camera movement, no cuts.\nThe same characters the whole time, exactly as in the image, they keep their fruit heads, no morphing. Nobody looks at the camera.\nACTION: {action}\n{dial}\nSOUND: {sound}. Voices stay clear. No subtitles, no music, no readable text anywhere.\nACTING: {acting}\n```\n")
open("LISTE_PLANS.md","w").write("\n".join(o))
