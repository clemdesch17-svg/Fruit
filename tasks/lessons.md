# Leçons

Format : [date] | ce qui a mal tourné | règle pour l'éviter

- [2026-11-19] | Le lien TikTok (vm.tiktok.com) n'a rien renvoyé à part la page vide « TikTok - Make Your Day » | Demander la légende, une capture d'écran ou une description du TikTok plutôt que de compter sur le lien
- [2026-11-19] | edge-tts échouait (certificat) derrière le proxy | Forcer certifi.where() vers /root/.ccr/ca-bundle.crt avant d'importer edge_tts
- [2026-11-19] | Couleurs hex à 8 caractères (#RRGGBBAA) rendues opaques → gros disque orange | hexc() doit lire le canal alpha ; vérifier chaque rendu sur une planche d'images avant de livrer
- [2026-11-19] | Sous-titres posés sur les visages | Garder les visages au-dessus de y≈1450 et les sous-titres à y≈1490–1650
- [2026-11-19] | Vidéos en dessin animé fait par code refusées : l'utilisateur veut le style hyper-réaliste « fruits IA » (ex. compte @rudyfruityia) avec de vraies voix | Ne pas livrer de rendu fait main pour ce projet ; passer par un générateur vidéo IA (Veo/Kling) + voix pro (ElevenLabs), et valider le style sur 1 plan test avant de tout produire
- [2026-11-21] | Règle mise à jour (décision utilisateur) | INTERDIT : dessiner des images ou créer des voix par code (PIL, moviepy pour générer des visuels, gTTS, pyttsx3). AUTORISÉ : appeler l'API Gemini (Nano Banana pour les images, modèle vidéo Gemini pour les clips avec dialogues français natifs) et assembler les clips avec ffmpeg
- [2026-11-21] | Veo 3.1 (Fast/Lite) demandé, mais arrêté dans l'API Gemini le 22/10/2026 (doc officielle) | Toujours vérifier noms de modèles et prix sur aistudio.google.com/docs avant d'écrire du code ; remplaçant = gemini-omni-1.2-flash
- [2026-12-05] | P3 P08 : l'image de départ S_figo contenait des néons « BAY » et une virgule de marque réelle sur les baskets → repris par Grok dans tout le clip | Avant de donner un prompt vidéo, demander/vérifier que l'image de départ n'a ni texte lisible ni logo réel ; sinon faire refaire l'image (« plain sneakers, no logo, signs with shapes only, no letters »)
- [2026-12-06] | delogo sur une basket entière (P11) a effacé la chaussure → trou visible | Pour un logo sur un objet qui bouge ou grand : préférer un zoom (punch) qui sort la zone du cadre ; delogo seulement pour une petite zone fixe en bord d'image, et toujours vérifier sur image zoomée
