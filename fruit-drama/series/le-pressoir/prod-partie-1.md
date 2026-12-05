# Le Pressoir — Production Partie 1/4

Plans COMBAT de 10 s (`duree: 10`, `entier: true` quand il y a des cris : le montage garde tout le clip), dialogues de 6 s resserrés autour de la voix, plans de coupe muets `garder: 2` ; le plan 13 (Figo retient le cageot) est un plan muet de 6 s gardé en entier (pas de `garder`). Coupe sèche partout (pas de `transition`, pas de « Précédemment »). Images : voir `grok-partie-1.md`.

```yaml
# fruitpipe:partie
partie: 1
total: 4
plans:
  - {n: 1, duree: 10, decor: arene, persos: [durian], image: "", video: "", repliques: [{perso: durian, texte: "Pathétique."}, {perso: durian, texte: "Suivant."}], entier: true}
  - {n: 2, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Bienvenuuue au PRESSOIR !!!"}, {perso: piment, texte: "Le chiffre sur leur front ? C'est leur FORCE… sur CENT !"}, {perso: piment, texte: "Ici, le K.O., c'est PRESSÉ !"}], debut: 0, fin: 8.6}
  - {n: 3, duree: 6, decor: arene, persos: [star, durian], image: "", video: "", repliques: [{perso: piment, texte: "Roi Durian, quatre-vingt-dix-neuf sur cent ! Star, quatre-vingt-huit !"}, {perso: star, texte: "Filmez bien, les nuls."}, {perso: durian, texte: "Cette année… personne sort entier."}]}
  - {n: 4, duree: 6, decor: arene, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: piment, texte: "Pitaya soixante-douze ! Grenad soixante-quatre ! Coco quatre-vingts !"}, {perso: grenad, texte: "OUAIS ! Ça va péter, wesh !"}, {perso: pitaya, texte: "Calme-toi, frérot."}, {perso: coco, texte: "…Bonjour."}]}
  - {n: 5, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [{perso: piment, texte: "Et enfin… Figo ! Niveau… CINQ… sur cent ?!"}, {perso: figo, texte: "…Salut."}, {perso: piment, texte: "Il s'est trompé de tournoi, le petit !"}]}
  - {n: 6, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Un cinq ? Dans MON arène ?"}, {perso: figo, texte: "Je veux pas d'histoires."}, {perso: durian, texte: "Les faibles… on les presse en premier."}]}
  - {n: 7, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [], debut: 1.2, fin: 4.2}
  - {n: 8, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "Épreuve un : la PLUIE DE CAGEOTS !"}, {perso: piment, texte: "Les vingt derniers debout passent !"}, {perso: piment, texte: "On presse ou on presse pas ?!"}]}
  - {n: 9, duree: 10, decor: arene, persos: [pitaya, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "Trop facile !"}, {perso: coco, texte: "Derrière toi."}, {perso: pitaya, texte: "Bien joué, les gars !"}], entier: true}
  - {n: 10, duree: 10, decor: arene, persos: [star, pitaya], image: "", video: "", repliques: [{perso: star, texte: "On danse, ma rose ?"}, {perso: pitaya, texte: "Rêve pas, la paillette !"}, {perso: star, texte: "Trop lente, chérie."}], entier: true}
  - {n: 11, duree: 6, decor: arene, persos: [star, pitaya], image: "", video: "", repliques: [{perso: star, texte: "Raté. Regarde en haut, ma belle."}, {perso: pitaya, texte: "Hein ?… Oh non."}, {perso: star, texte: "Bye bye, la rose !"}]}
  - {n: 12, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [], garder: 2}
  - {n: 13, duree: 6, decor: arene, persos: [pitaya, figo], image: "", video: "", repliques: []}
  - {n: 14, duree: 6, decor: arene, persos: [pitaya, figo], image: "", video: "", repliques: [{perso: pitaya, texte: "Qui m'a sauvée ? Il pèse une tonne !"}, {perso: figo, texte: "Personne. Les cageots, ça glisse."}, {perso: pitaya, texte: "Ça glisse ?! Sérieux ?!"}]}
  - {n: 15, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [{perso: piment, texte: "Figo, niveau cinq… QUALIFIÉ ?! Personne a rien vu !"}, {perso: figo, texte: "Tiens encore un peu… jusqu'à la finale."}]}
```
