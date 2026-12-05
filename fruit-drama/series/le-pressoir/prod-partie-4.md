# Le Pressoir — Production Partie 4/4

Plans COMBAT de 10 s (`duree: 10` ; `entier: true` quand il y a des cris, sinon le clip entier est gardé d'office), dialogues de 6 s resserrés autour de la voix, plans de coupe muets `garder: 2`. Coupe sèche partout (pas de `transition`, pas de « Précédemment »). Images : voir `grok-partie-4.md`.

```yaml
# fruitpipe:partie
partie: 4
total: 4
plans:
  - {n: 1, duree: 10, decor: arene, persos: [pitaya, durian], image: "", video: "", repliques: [{perso: durian, texte: "C'est tout, la rose ?"}, {perso: pitaya, texte: "Même pas commencé, hérisson !"}, {perso: durian, texte: "Moi, j'ai fini."}], entier: true}
  - {n: 2, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "La finale commence AVANT la cloche !!!"}]}
  - {n: 3, duree: 6, decor: arene, persos: [pitaya, figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Regarde bien, le cinq. Je presse ta rose."}, {perso: pitaya, texte: "Figo… vas-y. Montre-leur."}, {perso: figo, texte: "Lâche-la. Tout de suite."}]}
  - {n: 4, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [{perso: figo, texte: "Tu voulais mon vrai chiffre ? Le voilà."}, {perso: piment, texte: "C'est un huit couché ?! Non… L'INFINI !!!"}]}
  - {n: 5, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Impossible. Personne dépasse quatre-vingt-dix-neuf !"}, {perso: figo, texte: "Personne… sauf moi."}, {perso: durian, texte: "Je vais t'écraser, insecte !"}, {perso: figo, texte: "Essaie, pour voir."}]}
  - {n: 6, duree: 10, decor: arene, persos: [figo, durian], image: "", video: "", repliques: []}
  - {n: 7, duree: 6, decor: arene, persos: [pitaya, star, durian], image: "", video: "", repliques: [{perso: durian, texte: "Star ! Presse la rose ! C'est un ordre !"}, {perso: star, texte: "Un outil ? Regarde-moi désobéir."}, {perso: durian, texte: "Alors presse-toi aussi."}]}
  - {n: 8, duree: 6, decor: arene, persos: [pitaya, star, durian], image: "", video: "", repliques: [], garder: 2}
  - {n: 9, duree: 6, decor: arene, persos: [pitaya, figo], image: "", video: "", repliques: [{perso: pitaya, texte: "Elle m'a protégée… Star."}, {perso: figo, texte: "Je sais. Reste là."}, {perso: pitaya, texte: "Figo… presse-le."}]}
  - {n: 10, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Un cinq… ne bat pas un roi !"}, {perso: figo, texte: "J'ai jamais été un cinq."}]}
  - {n: 11, duree: 10, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "Tombe !"}, {perso: durian, texte: "TOMBE !!!"}, {perso: figo, texte: "Non."}], entier: true}
  - {n: 12, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [], garder: 2}
  - {n: 13, duree: 10, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [{perso: durian, texte: "PRESSOIR ROYAL !!!"}], entier: true}
  - {n: 14, duree: 6, decor: arene, persos: [figo, durian], image: "", video: "", repliques: [], garder: 2}
  - {n: 15, duree: 6, decor: cabine, persos: [piment], image: "", video: "", repliques: [{perso: piment, texte: "LE ROI EST PRESSÉ !!!"}, {perso: piment, texte: "Nouveau champion du Pressoir… niveau INFINI !!!"}, {perso: piment, texte: "Le Pressoir a jamais vu ça !"}]}
  - {n: 16, duree: 6, decor: arene, persos: [figo], image: "", video: "", repliques: [], garder: 2}
  - {n: 17, duree: 6, decor: arene, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "On est revenus, frérot ! T'es INFINI ?!"}, {perso: coco, texte: "Je savais… petit."}, {perso: pitaya, texte: "Pas mal, pour un cinq."}, {perso: figo, texte: "Grâce à vous."}]}
  - {n: 18, duree: 6, decor: arene, persos: [pitaya, figo, grenad, coco], image: "", video: "", repliques: [{perso: grenad, texte: "C'est qui, lui ?!"}, {perso: boss, texte: "Joli, le cinq. Maintenant… viens me presser, moi."}, {perso: figo, texte: "Lui aussi."}]}
```
