STYLE="Pixar-style 3D animation, ultra detailed, warm cinematic lighting, shallow depth of field, glossy realistic fruit skin with tiny water droplets, big expressive eyes, anthropomorphic fruit characters with arms and legs, vertical 9:16"
C={
"COCO":"A round anthropomorphic coconut character with arms and legs, rough brown hairy shell with wild messy coconut fibers forming shaggy hair and a tangled beard full of crumbs, kind tired blue eyes, slightly chubby, shirtless with sauce stains on the shell, torn grey sweat shorts with paint and food stains, barefoot, a small faded golden drop-shaped mark on his shoulder",
"COCO_APRES":"The same round coconut character transformed: coconut fibers trimmed into a short neat beard and slicked-back hair, confident calm blue eyes, sharp tailored black suit, black shirt, black tie, a small gold drop-shaped pin on the lapel, upright posture, polished plain black shoes with no logo",
"FRAISIA":"A glossy bright red strawberry woman character with arms and legs, tiny golden seeds on her skin, big blue eyes with long lashes, red lipstick, green strawberry leaves styled into an elegant braided bun, burgundy fitted blazer with matching pencil skirt, white blouse, ruby pendant, gold bracelets, burgundy leather handbag, plain red high heels",
"PINO":"A shiny golden pineapple man character with arms and legs, diamond-pattern textured skin, spiky green leaf crown gelled straight up, smug half-closed brown eyes, thin goatee, black satin shirt open at the collar, thick gold chain, black blazer, gold watch, sunglasses pushed on top of his leaves, plain black loafers",
"PRUNEAU":"An old wrinkled dark purple prune man character with arms and legs, deep wrinkles, round gold-rimmed glasses, big white moustache, kind wise eyes, grey pinstripe three-piece suit, burgundy tie, white pocket square, slightly hunched",
}
V={"COCO":"man in his mid-thirties, deep calm soft voice, slow, a little tired, gentle",
"FRAISIA":"woman around thirty, high quick sharp voice, sarcastic, a little mocking laugh",
"PINO":"young man, nasal smug voice, drawls the ends of words",
"PRUNEAU":"old man around seventy, warm trembling voice, slow, emotional"}
D={"cuisine":"cozy but messy suburban kitchen, warm evening light, sink overflowing with dirty plates, stained checkered dish towel, marble island, fruit bowl",
"salon":"warm living room at night, beige sofa, a big round mirror on the wall, soft lamp light, kitchen door half open in the background",
"garage":"dim cluttered garage at night, a single hanging bulb, stacked cardboard boxes with no writing, an old wooden trunk",
"sdb":"small bathroom, foggy mirror, warm light, white tiles",
"bureau":"classic executive office at night, dark wood desk, leather chesterfield chair, bookshelves, big window with city lights"}
INVIT="a golden invitation card with only an embossed golden drop shape, no letters"
CARNET="an old worn brown leather recipe notebook with a golden drop shape embossed on the cover, no letters"
NAMES={"COCO":"COCO","COCO_APRES":"COCO","FRAISIA":"FRAISIA","PINO":"PINO","PRUNEAU":"MR PRUNEAU"}
POS={"COCO":"1st from the left","COCO_APRES":"2nd from the left","FRAISIA":"3rd from the left","PINO":"4th from the left","PRUNEAU":"5th from the left"}

out=[]
w=out.append
w("# LE MARI CACHÉ — Partie 1 — prompts Grok (méthode V3)\n")
w("**Ordre :** 1) la planche casting (une seule image, une fois pour toute la série). 2) Pour chaque clip : IMAGE de départ (Grok Image, références jointes **dans l'ordre**) → tu me l'envoies, je valide → VIDÉO (Grok Imagine, **6 s**, l'image validée en image de départ). Fichiers : `C01.mp4`, `C01b.mp4` (variante)…\n")
w("## A. Planche casting unique (Grok Image, format 16:9 horizontal : 5 persos plus grands et plus nets) — UNE seule image pour toute la série\n")
w("Génère 2-4 essais, garde celle où les 5 sont nets, séparés, sans texte. C'est la **seule** référence à joindre ensuite (image1) ; chaque prompt dit quel personnage prendre par sa **place dans la rangée**.\n")
w(f"```\nCreate one single horizontal 16:9 image, no comment. A character lineup sheet: five different characters standing side by side in one straight row, full body from head to feet, all facing three-quarter toward the viewer, same scale, clearly separated with space between them, nobody overlapping, plain light grey studio background, even soft lighting. {STYLE.replace(', vertical 9:16','')}. From left to right: 1) COCO BEFORE: {C['COCO']}, shy kind smile. 2) COCO AFTER (the same coconut, same face, same shell color): {C['COCO_APRES'].replace('The same round coconut character transformed: ','')}, calm confident half-smile. 3) FRAISIA: {C['FRAISIA']}, arms crossed, smug smile. 4) PINO: {C['PINO']}, smug grin. 5) MR PRUNEAU: {C['PRUNEAU']}, kind wise smile. Each character appears only once. No text, no names, no labels, no numbers, no letters, no logos, no watermark anywhere.\n```\n")
clips=[
# id, refs, shot/composition, setting, camera, action, dialogue list[(char,position desc,line,delivery)], sound, note
("C01","Plans 1-2 · hook",["FRAISIA","COCO"],
 "medium two-shot at eye level, framed from the waist up. On the left, Fraisia in three-quarter view, chin up, holding a small perfume bottle with no label pointed at Coco, disgusted face. On the right, Coco at the sink, soap foam on his shell, holding a yellow-green sponge, surprised shy smile.","cuisine",
 "a slow push-in toward the two characters",
 "Fraisia sprays perfume on Coco twice, a small mist cloud; Coco blinks and smiles awkwardly.",
 [("FRAISIA","on the left, the strawberry woman","Bouge pas. Tu sens le frigo.","disgusted, sarcastic"),("COCO","on the right, the hairy coconut","Pas grave. Bonsoir quand même.","softly, a shy smile")],
 "perfume spray, running water, a plate clinking"),
("C02","Plans 3-4",["FRAISIA","COCO"],
 "medium close-up of Fraisia, framed from the chest up, in three-quarter view, holding up "+INVIT+" next to her face, proud dreamy smile. Coco is blurred in the background at the sink.","cuisine",
 "a slow push-in on Fraisia's face",
 "Fraisia shows off the golden card, then presses it to her chest, dreaming.",
 [("FRAISIA","the strawberry woman in the front","Ce soir, les dix ans de Nectar. Le fondateur mystère se montre enfin.","excited, proud, fast")],
 "quiet kitchen ambience, water running"),
("C03","Plans 5-6",["COCO","FRAISIA"],
 "over-the-shoulder shot: in the foreground on the right, a close-up of Coco's face at the sink, he has stopped scrubbing, a strange intense look; in the background on the left, Fraisia fixing her earring in focus.","cuisine",
 "a very slow push-in on Coco's face",
 "Coco freezes with the sponge in his hand; Fraisia fixes her earring without looking at him.",
 [("COCO","the hairy coconut in the foreground","Ah... ce soir ?","quiet, surprised, almost a whisper"),("FRAISIA","the strawberry woman in the background","Et il nomme la directrice. Moi.","proud, sharp")],
 "the water stops, a faucet squeak"),
("C04","Plans 7-8",["COCO","FRAISIA"],
 "medium two-shot from the waist up. On the left, Coco drying his hands on the stained checkered dish towel, hopeful smile. On the right, Fraisia facing him, starting to laugh, hand on her chest.","cuisine",
 "a slow sideways tracking shot",
 "Coco steps forward hopefully; Fraisia bursts out laughing at him.",
 [("COCO","on the left, the hairy coconut","Je viens t'applaudir, alors ?","hopeful, gentle"),("FRAISIA","on the right, the strawberry woman","Toi ? Avec ta coque qui pèle ?","bursting into mocking laughter")],
 "mocking laugh, kitchen ambience"),
("C05","Plans 9-10",["FRAISIA","COCO"],
 "close two-shot from the chest up. On the left, Fraisia pinching and pulling one coconut fiber from Coco's tangled beard with two fingers, disgusted face. On the right, Coco, his eyes starting to drop, sad.","cuisine",
 "a slow push-in toward Coco's face",
 "Fraisia pulls the fiber and flicks it away; Coco lowers his eyes.",
 [("FRAISIA","on the left, the strawberry woman","T'es le gars des cartons, Coco.","cold, disgusted"),("COCO","on the right, the hairy coconut","Pas grave.","very quiet, hurt, almost a whisper")],
 "a soft sad piano note"),
("C06","Plan 11",["FRAISIA","COCO"],
 "low-angle medium two-shot. In the foreground on the left, Fraisia holding her burgundy handbag, pointing at the sink full of dirty plates. On the right, a little further, Coco standing with his head lowered, holding the sponge.","cuisine",
 "a slow push-in toward Fraisia",
 "Fraisia points at the sink, then turns her head away proudly; Coco nods slowly.",
 [("FRAISIA","the strawberry woman in the foreground","Tu restes. Et tu frottes.","cold order, sharp")],
 "high heels clicking on the floor"),
("C07","Plans 12-13",["FRAISIA"],
 "medium shot in front of the big round mirror: Fraisia applying red lipstick, her phone in her other hand held flat with the screen facing her (screen not visible), her reflection in the mirror.","salon",
 "a slow push-in toward the mirror",
 "Fraisia puts on lipstick while talking on speakerphone; a male voice answers from the phone speaker.",
 [("FRAISIA","the strawberry woman","Pino ? Réglé. Il reste au placard.","sly, satisfied"),("PINO","a voice coming out of the phone speaker, slightly tinny","Et après le poste, tu le largues ?","smug")],
 "soft tense music-free ambience, phone speaker sound"),
("C08","Plans 14-15",["FRAISIA"],
 "medium close-up of Fraisia in front of the mirror, laughing, phone held flat on speaker with the screen facing her (not visible).","salon",
 "a slow orbit around Fraisia",
 "Fraisia laughs and admires herself in the mirror; the male voice laughs back from the phone speaker.",
 [("FRAISIA","the strawberry woman","Dès lundi. Il garde ses éponges.","laughing, cruel"),("PINO","a voice coming out of the phone speaker, slightly tinny","T'es trop forte, toi.","smug, laughing")],
 "two laughs, phone speaker sound"),
("C09","Plans 16-17 · relance (2 variantes)",["COCO"],
 "medium close-up of Coco standing behind the half-open kitchen door in the shadow, holding a white plate, eyes wide, frozen, listening; warm light from the living room on his face.","cuisine",
 "a slow push-in to a close-up of his face",
 "the plate slips from his hands and shatters on the floor; a single tear rolls down his shell.",
 [("COCO","the hairy coconut","Dix ans que je me cache... pour elle.","whispering, heartbroken, after the plate breaks")],
 "a plate shattering, then silence and a sad low note"),
("C10","Plans 18-19",["COCO"],
 "medium shot of Coco alone at the marble island, "+INVIT+" lying on the island in front of him, his hands on the counter, sad; the front door visible far in the background.","cuisine",
 "a slow push-in from Coco to the golden card",
 "the front door slams far behind him; Coco looks down at the golden drop on the card and his sad face slowly turns serious and determined.",
 [("COCO","the hairy coconut","Pour rien.","quiet, bitter")],
 "a door slamming in the distance, a deep note"),
("C11","Plans 20-21",["COCO"],
 "medium shot, slightly low angle: Coco kneeling in front of the open old wooden trunk, holding "+CARNET+" in both hands, looking at it with emotion; a black garment bag folded inside the trunk.","garage",
 "a slow push-in toward Coco's face",
 "Coco runs his thumb over the golden drop on the notebook, then squeezes it against his chest, his jaw tightening. The notebook stays closed.",
 [("COCO","the hairy coconut","Mamie... t'avais raison. Elle veut le fondateur ?","emotional, then cold and determined")],
 "a creaking trunk lid, a slow rising beat"),
("C12","Plan 22",["COCO"],
 "medium close-up: Coco standing, holding up a black garment bag already half unzipped, showing a sharp black suit with a small gold drop-shaped pin on the lapel.","garage",
 "a slow push-in toward the gold pin",
 "Coco pulls the zipper down a little more and a confident half-smile appears.",
 [("COCO","the hairy coconut","Elle va l'avoir.","calm, confident")],
 "a zipper, a deep boom"),
("C13","Plan 23",["COCO"],
 "medium close-up in front of the foggy mirror: Coco holding an electric beard trimmer against his tangled beard, his reflection in the mirror, determined look.","sdb",
 "a slow push-in toward the mirror",
 "Coco trims his messy coconut fibers; tufts of fiber fall into the sink, his face becomes neater.",
 [("COCO","the coconut","Fini, le gars des cartons.","determined, low")],
 "electric trimmer buzzing, a rising beat"),
("C14","Plans 24 + 26",["COCO"],
 "close-up of Coco in the bathroom, half of his beard neatly trimmed, an old phone at his ear (screen not visible), serious determined eyes, three-quarter view.","sdb",
 "a very slow push-in on his eyes",
 "Coco talks on the phone, calm and serious, a tiny confident smile at the end.",
 [("COCO","the coconut","Pruneau. C'est moi. Annule ton discours. Ce soir, c'est moi qui parle.","calm, slow, firm, every word weighs")],
 "quiet bathroom ambience, phone line"),
("C15","Plans 25 + 27 · cliffhanger (2 variantes)",["PRUNEAU"],
 "medium shot of Mr Pruneau in his office at night, sitting in the leather chesterfield chair, an old phone at his ear (screen not visible), stunned.","bureau",
 "a slow push-in toward his face",
 "Mr Pruneau slowly stands up with the phone at his ear, moved, a tear behind his glasses, then a proud smile.",
 [("PRUNEAU","the old prune man","Vous êtes sûr, mon petit ? ... Bien, Monsieur le fondateur.","trembling, moved, proud")],
 "a clock ticking, then a deep boom"),
]
w("\n## B. Clips de la Partie 1 (image de départ → vidéo 6 s)\n")
for cid,label,refs_,comp,dec,cam,action,dia,sound in clips:
    refline="image1 = the CASTING SHEET (five characters in a row). Use only: "+", ".join(f"{NAMES[k]}{' after transformation' if k=='COCO_APRES' else (' before transformation' if k=='COCO' else '')} (the {POS[k]} on the sheet)" for k in refs_)+". Do not show the other characters of the sheet"
    chars=" ".join(f"{NAMES[k]}: {C[k]}." for k in refs_)
    objs=""
    w(f"## {cid} — {label}\n**Joins :** la planche casting (image1)\n\n**IMAGE (Grok Image) :**\n```\nCreate one single vertical 9:16 image, no comment. Use the attached reference images: {refline}. Keep every character exactly as on the sheet: same face, same fruit body, same colors, same outfit. This scene belongs to the same story as the previous scenes. {STYLE}. Characters: {chars} SHOT: {comp} Setting: {D[dec]}. Nobody looks at the camera. No text, no letters, no logos, no watermark anywhere in the image.\n```\n")
    lines=" Then ".join(f"{NAMES[k]} ({pos}), {V[k]}, {dl}: \"{l}\"" for k,pos,l,dl in dia)
    w(f"**VIDÉO (Grok Imagine, 6 s) :**\n```\n{STYLE}.\nThe first frame is exactly the start image: same framing, same characters, same places, same lighting.\nCAMERA: {cam}. Only this one camera movement, no cuts.\nThe same characters the whole time, exactly as in the image, nobody leaves the shot, nobody changes places, they keep their fruit bodies, no morphing. Nobody looks at the camera.\nACTION: {action}\nDIALOGUE, the talking starts at the very first frame, no silence before: {lines} All in French, real human voice acting like a French-dubbed animated movie, natural breathing, real emotion, never robotic. Only these lines, no other words.\nSOUND: {sound}. Voices stay clear. No subtitles, no music, no readable text anywhere.\n```\n")
open("/home/user/Fruit/fruit-drama/series/le-mari-cache/episodes/S01E01/prompts/LISTE_PLANS.md","w").write("\n".join(out))
