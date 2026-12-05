# Le Pressoir — Production Partie 2/4 (refonte 13 plans)

COMBAT de 10 s gardés entiers (`entier: true`), plan 9 dialogue de 10 s, dialogues de 6 s resserrés autour de la voix, plans de coupe muets `garder`. Coupe sèche partout. Durée visée ≈ 1:25 avec la carte de fin. Prompts : `grok-partie-2.md`.

```yaml
# fruitpipe:partie
partie: 2
total: 4
plans:
  - {n: 1, duree: 6, decor: vestiaire, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Tu respires encore, le cinq ?"}, {perso: figo, texte: "Apparemment."}, {perso: durian, texte: "Au labyrinthe… je t'écrase."}, {perso: figo, texte: "On verra."}], debut: 0, fin: 8.5}
  - {n: 2, duree: 6, decor: vestiaire, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "Wesh, le piquant t'a dans le viseur, frérot !"}, {perso: pitaya, texte: "On fait équipe. Tous les quatre."}, {perso: coco, texte: "…Je vous protège."}, {perso: figo, texte: "…D'accord."}], debut: 0, fin: 9.3}
  - {n: 3, duree: 6, decor: vestiaire, persos: [star, durian], image: "", video: "", repliques: [{perso: durian, texte: "Star. Le cinq… je le veux dehors."}, {perso: star, texte: "Le labyrinthe ? Laisse-moi faire, mon roi."}, {perso: durian, texte: "Et filme tout."}]}
  - {n: 4, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Le petit cinq est encore là ?! Par miracle !"}, {perso: piment, texte: "Épreuve deux : le LABYRINTHE !"}, {perso: piment, texte: "Sortez vite… ou finissez PRESSÉS !"}]}
  - {n: 5, duree: 6, decor: labyrinthe, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "Wesh, on tourne en rond depuis une heure !"}, {perso: pitaya, texte: "T'as dit « à droite », génie."}, {perso: coco, texte: "Je vous porte… si vous voulez."}, {perso: star, texte: "Coucou, les losers. Perdus ?"}]}
  - {n: 6, duree: 10, decor: labyrinthe, persos: [grenad, star], image: "", video: "", repliques: [{perso: grenad, texte: "Descends si t'es chaude, l'étoile !"}, {perso: star, texte: "Avec plaisir, chéri."}, {perso: star, texte: "En duel… plus tard, pépin."}], entier: true}
  - {n: 7, duree: 6, decor: labyrinthe, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: coco, texte: "Trop… lourd…"}, {perso: grenad, texte: "Lâche pas, Coco !"}, {perso: pitaya, texte: "Pousse ! Pousse !"}, {perso: coco, texte: "Partez… sans moi."}]}
  - {n: 8, duree: 6, decor: labyrinthe, persos: [figo], image: "", video: "", repliques: [], garder: 2.5}
  - {n: 9, duree: 10, decor: labyrinthe, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: figo, texte: "Sortez."}, {perso: grenad, texte: "Frérot… tes yeux… ils sont VIOLETS !"}, {perso: pitaya, texte: "Tu l'as soulevée… d'une main ?!"}, {perso: coco, texte: "Petit… qui es-tu ?"}, {perso: figo, texte: "Personne doit savoir. Promettez."}, {perso: grenad, texte: "Juré ! …Mais c'était trop stylé."}]}
  - {n: 10, duree: 10, decor: labyrinthe, persos: [figo, brute], image: "", video: "", repliques: [{perso: brute, texte: "Star m'envoie ! T'es fini !"}, {perso: figo, texte: "J'veux pas me battre."}, {perso: figo, texte: "Pardon."}], entier: true}
  - {n: 11, duree: 6, decor: labyrinthe, persos: [figo, brute], image: "", video: "", repliques: [], garder: 2}
  - {n: 12, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Le petit cinq sort PREMIER ?!"}, {perso: piment, texte: "J'l'ai même pas vu passer !"}, {perso: piment, texte: "Les caméras ont planté ?!"}]}
  - {n: 13, duree: 6, decor: vestiaire, persos: [star, durian], image: "", video: "", repliques: [{perso: star, texte: "Regarde ça, mon roi."}, {perso: durian, texte: "…Lui ? Ça ?"}, {perso: star, texte: "Ce cinq ment."}, {perso: durian, texte: "Alors on le presse. Lui… et ses amis."}]}
```
