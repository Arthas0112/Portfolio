# Guide de l'équipe — Portfolio jouable de Haritiana

## Le projet
- Site statique servi par GitHub Pages sur https://haritiana.is-a.dev (branche `main`, fichier `.nojekyll`, domaine dans `CNAME`).
- Tout tient dans `index.html` : HTML, CSS et moteur de jeu en JavaScript pur (canvas, physique, caméra, parallaxe, collisions, sauvegarde locale, sons synthétisés). Aucune librairie, aucun build.
- Jeu de plateforme en pixel art inspiré de Madagascar : chaque panneau, coffre ou drapeau ouvre une partie du portfolio (métiers, Nona, quêtes, parcours, contact).
- Mode classique sous le jeu (`#classique`), en français et en anglais (`#langBtn`).
- Ressources : `sprites/` (WebP générés avec SpriteCook), `img/` (captures de projets en WebP), `audio/game-music.mp3` (« Calm Bay », Pixabay), `cv/` (PDF FR et EN).
- Statistiques : GoatCounter.

## Ce que veut Haritiana
- Simple, dynamique, innovant, compris en quelques secondes. Peu de texte : on découvre en jouant.
- Rendu fait main, pas « généré par IA ». Animations soignées et parallaxe sur tout le site, pas seulement dans le jeu.
- Le jeu reste toujours sur le site : c'est son identité. On garde le style pixel art actuel.
- Musique : électro douce et piano, sonorités modernes avec de vrais instruments. Pas de styles malgaches (tsapiky, etc.) pour la musique.
- Pas de style voxel.
- Public visé : recruteurs tech à l'étranger (CDI à distance ou avec relocalisation). Le site doit leur donner envie d'appeler.

## Règles pour tous les agents
- Ne jamais pousser sur `main` directement : travailler sur une branche `equipe/<sujet>` et ouvrir une pull request.
- Ne jamais committer de secret, clé d'API ou e-mail privé.
- Garder le site sans build et sans dépendance. Toute nouvelle image en WebP, aussi légère que possible.
- Tester sur ordinateur (1280×720) et mobile (390×844, portrait et paysage) avant de livrer.
- Pas de commentaires dans le code.
- Respecter le droit d'auteur : pas de sprites, musiques ou polices sans licence libre ; créditer les ressources CC-BY.
- Chaque itération écrit ses traces dans `.claude/team/iterations/<date>-<sujet>/` : plan, captures, verdicts, rapport.
- Une boucle s'arrête dès que les juges valident, ou au bout de 3 tours. On montre alors à Haritiana ce qui reste.
