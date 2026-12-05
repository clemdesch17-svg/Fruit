# Le Pressoir — Production Partie 3/4

Plans COMBAT de 10 s (`duree: 10`, `entier: true` quand il y a des cris : le montage garde tout le clip), dialogues de 6 s resserrés autour de la voix, plans de coupe muets `garder: 2`. Coupe sèche partout (pas de `transition`, pas de « Précédemment »). Images : voir `grok-partie-3.md`.

```yaml
# fruitpipe:partie
partie: 3
total: 4
plans:
  - {n: 1, duree: 6, decor: arene, persos: [coco, durian], image: "", video: "", repliques: [{perso: durian, texte: "Ta coquille indestructible ? Regarde-la craquer."}, {perso: coco, texte: "Je tiens… pour mes amis."}, {perso: durian, texte: "Tes amis vont te regarder tomber."}]}
  - {n: 2, duree: 10, decor: arene, persos: [coco, durian], image: "", video: "", repliques: [{perso: durian, texte: "Craque !"}, {perso: coco, texte: "…Ça va."}], entier: true}
  - {n: 3, duree: 6, decor: arene, persos: [coco, durian], image: "", video: "", repliques: [], garder: 2}
  - {n: 4, duree: 6, decor: arene, persos: [pitaya, figo, grenad], image: "", video: "", repliques: [{perso: grenad, texte: "COCO !!! Non non non !"}, {perso: figo, texte: "Il va payer."}, {perso: pitaya, texte: "Pas ici, Figo. Tout le monde regarde."}]}
  - {n: 5, duree: 6, decor: arene, persos: [durian], image: "", video: "", repliques: [{perso: durian, texte: "Huez plus fort ! J'adore ça."}, {perso: durian, texte: "Le prochain… c'est votre petit cinq."}]}
  - {n: 6, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "K.O. ! Coco est PRESSÉ… mais il respire !"}, {perso: piment, texte: "Duel suivant : Grenad… contre Star !"}, {perso: piment, texte: "Ça va faire des étincelles !"}]}
  - {n: 7, duree: 6, decor: arene, persos: [pitaya, figo, grenad], image: "", video: "", repliques: [{perso: grenad, texte: "Coco m'a toujours protégé, moi."}, {perso: figo, texte: "Fais attention."}, {perso: grenad, texte: "Cette fois… c'est moi qui protège."}]}
  - {n: 8, duree: 6, decor: arene, persos: [grenad, star], image: "", video: "", repliques: [{perso: grenad, texte: "C'est pour Coco, l'étoile ! Tu vas cramer !"}, {perso: star, texte: "Oh, il est mignon. Il crie."}, {perso: grenad, texte: "RAFALE DE PÉPINS !"}]}
  - {n: 9, duree: 10, decor: arene, persos: [grenad, star], image: "", video: "", repliques: [{perso: grenad, texte: "Je l'ai touchée !"}, {perso: grenad, texte: "Figo… finis le job."}, {perso: star, texte: "Bye bye, pépin."}], entier: true}
  - {n: 10, duree: 6, decor: arene, persos: [grenad, star], image: "", video: "", repliques: [], garder: 2}
  - {n: 11, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [], garder: 2}
  - {n: 12, duree: 6, decor: arene, persos: [star, durian], image: "", video: "", repliques: [{perso: durian, texte: "Bon travail, mon petit outil."}, {perso: durian, texte: "En finale… je la sacrifierai s'il faut."}, {perso: star, texte: "…J'ai tout entendu."}]}
  - {n: 13, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Attendez… le Roi Durian demande le micro !"}, {perso: piment, texte: "Il dit qu'il y a un TRICHEUR dans l'arène !"}, {perso: piment, texte: "Ça sent le scandale !!!"}]}
  - {n: 14, duree: 6, decor: arene, persos: [pitaya, figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Regardez ce cinq ! Il TRICHE !"}, {perso: figo, texte: "J'ai rien fait."}, {perso: durian, texte: "Je vais t'enfumer, tricheur !"}]}
  - {n: 15, duree: 6, decor: arene, persos: [durian], image: "", video: "", repliques: [], garder: 2}
  - {n: 16, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [], garder: 2}
  - {n: 17, duree: 6, decor: arene, persos: [pitaya, figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Ta main… a pas bougé."}, {perso: durian, texte: "En finale, je presse ta rose."}, {perso: figo, texte: "Approche-la… et tu verras."}]}
  - {n: 18, duree: 6, decor: arene, persos: [pitaya, figo], image: "", video: "", repliques: [{perso: pitaya, texte: "J'ai vu. Ta main, contre le roi."}, {perso: figo, texte: "Ils ont pressé nos frères."}, {perso: pitaya, texte: "Alors on le presse. Ensemble."}]}
  - {n: 19, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Mesdames et messieurs… c'est LA FINALE !"}, {perso: piment, texte: "Le Roi Durian, quatre-vingt-dix-neuf…"}, {perso: piment, texte: "contre le petit tricheur à CINQ !!!"}]}
```
