# Le Pressoir — Production Partie 2/4

Plans COMBAT de 10 s (`duree: 10`, `entier: true` quand il y a des cris : le montage garde tout le clip), dialogues de 6 s resserrés autour de la voix, plans de coupe muets `garder: 2`. Le plan 12 ENCHAÎNE depuis la dernière image du plan 11. Coupe sèche partout (pas de `transition`, pas de « Précédemment »). Images : voir `grok-partie-2.md`.

```yaml
# fruitpipe:partie
partie: 2
total: 4
plans:
  - {n: 1, duree: 6, decor: vestiaire, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Tu respires encore, le cinq ?"}, {perso: figo, texte: "Apparemment."}, {perso: durian, texte: "Au labyrinthe… je t'écrase."}, {perso: figo, texte: "On verra."}]}
  - {n: 2, duree: 6, decor: vestiaire, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "Wesh, le piquant t'a dans le viseur !"}, {perso: pitaya, texte: "On fait équipe. Tous les quatre."}, {perso: coco, texte: "Je vous protège."}, {perso: figo, texte: "…D'accord."}]}
  - {n: 3, duree: 6, decor: vestiaire, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [], garder: 2}
  - {n: 4, duree: 6, decor: vestiaire, persos: [star, durian], image: "", video: "", repliques: [{perso: durian, texte: "Star. Le cinq… je le veux dehors."}, {perso: star, texte: "Le labyrinthe ? Je m'en occupe, mon roi."}, {perso: durian, texte: "Et filme tout."}]}
  - {n: 5, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Le petit cinq a survécu ?! Par miracle !"}, {perso: piment, texte: "Épreuve deux : le LABYRINTHE !"}, {perso: piment, texte: "Sortez vite… ou finissez PRESSÉS !"}]}
  - {n: 6, duree: 6, decor: labyrinthe, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "Wesh, on tourne en rond depuis une heure !"}, {perso: pitaya, texte: "T'as dit « à droite », génie."}, {perso: coco, texte: "Je vous porte… si vous êtes fatigués."}, {perso: grenad, texte: "…Ouais, vas-y."}]}
  - {n: 7, duree: 6, decor: labyrinthe, persos: [grenad, star], image: "", video: "", repliques: [{perso: star, texte: "Coucou, les losers. Perdus ?"}, {perso: grenad, texte: "La star ! Descends si t'es chaude !"}, {perso: star, texte: "Avec plaisir, chéri."}, {perso: grenad, texte: "Viens !"}]}
  - {n: 8, duree: 10, decor: labyrinthe, persos: [grenad, star], image: "", video: "", repliques: [{perso: grenad, texte: "Reviens ici, l'étoile !"}, {perso: star, texte: "En duel… plus tard, pépin."}], entier: true}
  - {n: 9, duree: 6, decor: labyrinthe, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: coco, texte: "Trop… lourd…"}, {perso: grenad, texte: "Lâche pas, Coco !"}, {perso: pitaya, texte: "Poussez ! Poussez !"}, {perso: coco, texte: "Partez… sans moi."}]}
  - {n: 10, duree: 6, decor: labyrinthe, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [], garder: 2}
  - {n: 11, duree: 6, decor: labyrinthe, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: figo, texte: "Sortez. Maintenant."}, {perso: grenad, texte: "Frérot… tes yeux… ils sont VIOLETS !"}, {perso: pitaya, texte: "D'une main ?!"}, {perso: coco, texte: "Petit… qui es-tu ?"}]}
  - {n: 12, duree: 6, decor: labyrinthe, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: figo, texte: "Personne doit savoir. Promettez."}, {perso: grenad, texte: "Juré ! …Mais c'était trop stylé, frérot."}, {perso: pitaya, texte: "Ton secret est en sécurité, le cinq."}]}
  - {n: 13, duree: 6, decor: labyrinthe, persos: [figo, star], image: "", video: "", repliques: [{perso: star, texte: "Je t'ai trouvé un copain. Soixante-dix. Souris, je filme."}, {perso: figo, texte: "J'veux pas me battre."}]}
  - {n: 14, duree: 10, decor: labyrinthe, persos: [figo], image: "", video: "", repliques: [{perso: figo, texte: "Pardon."}], entier: true}
  - {n: 15, duree: 6, decor: labyrinthe, persos: [figo], image: "", video: "", repliques: [], garder: 2}
  - {n: 16, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Le petit cinq sort PREMIER !"}, {perso: piment, texte: "Je l'ai même pas vu passer !"}, {perso: piment, texte: "Les caméras ont planté ?!"}]}
  - {n: 17, duree: 6, decor: vestiaire, persos: [star, durian], image: "", video: "", repliques: [{perso: star, texte: "Regarde ça, mon roi."}, {perso: durian, texte: "…Lui ? Ça ?"}, {perso: star, texte: "Ce cinq ment."}, {perso: durian, texte: "Alors on le presse. Lui… et ses amis."}]}
```
