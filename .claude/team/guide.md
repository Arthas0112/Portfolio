# Guide de l'équipe — Portfolio jouable de Haritiana

## Le projet
- Site statique servi par GitHub Pages sur https://haritiana.is-a.dev (branche `main`, fichier `.nojekyll`, domaine dans `CNAME`).
- Tout tient dans `index.html` : HTML, CSS et moteur de jeu en JavaScript pur (canvas, physique, caméra, parallaxe, collisions, sauvegarde locale, sons synthétisés). Aucune librairie, aucun build.
- Jeu de plateforme en pixel art : chaque panneau, coffre ou drapeau ouvre une partie du portfolio (métiers, Nona, quêtes, parcours, contact).
- Le décor actuel à thème Madagascar (baobabs, ravenalas, lémurien, zébu, fody, villageois) n'a **jamais été choisi par Haritiana** : il avait été proposé par erreur lors d'une session précédente. Ce n'est pas la direction artistique du site. Ne pas l'étendre, ne pas créer de nouveaux éléments sur ce thème ; il sera remplacé par la direction que Haritiana validera.
- Univers choisi par Haritiana (2026-12-03) : **un mélange de trois univers** — monde tech / cyber (néons, serveurs, data centers, robots), fantasy RPG classique (forêt, village, château, donjon, esprit Zelda / Final Fantasy rétro) et ville moderne de développeur (rues, bureau, café, studio). Au ui-ux-designer de proposer comment les marier (par exemple un niveau par univers, ou une ville où le médiéval et le cyber se rencontrent) et de faire valider la proposition avant toute production de sprites.
- Mode classique sous le jeu (`#classique`), en français et en anglais (`#langBtn`).
- Ressources : `sprites/` (WebP générés avec SpriteCook), `img/` (captures de projets en WebP), `audio/game-music.mp3` (« Calm Bay », Pixabay), `cv/` (PDF FR et EN).
- Statistiques : GoatCounter.

## Ce que veut Haritiana
- Simple, dynamique, innovant, compris en quelques secondes. Peu de texte : on découvre en jouant.
- Rendu fait main, pas « généré par IA ». Animations soignées et parallaxe sur tout le site, pas seulement dans le jeu.
- Le jeu reste toujours sur le site : c'est son identité. On garde le pixel art et le principe du jeu de plateforme ; le thème du monde reste à définir avec Haritiana.
- Musique : électro douce et piano, sonorités modernes avec de vrais instruments. Pas de styles malgaches (tsapiky, etc.) pour la musique.
- Pas de style voxel.
- Public visé : recruteurs tech à l'étranger (CDI à distance ou avec relocalisation) et tous les visiteurs. Ils doivent être bluffés et admiratifs, s'en souvenir, et avoir envie de recruter Haritiana ou d'aimer ce qu'ils voient.

## Règles pour tous les agents
- Ne jamais pousser sur `main` directement : travailler sur une branche `equipe/<sujet>` et ouvrir une pull request.
- Ne jamais committer de secret, clé d'API ou e-mail privé.
- Garder le site sans build et sans dépendance. Toute nouvelle image en WebP, aussi légère que possible.
- Tester sur ordinateur (1280×720) et mobile (390×844, portrait et paysage) avant de livrer.
- Pas de commentaires dans le code.
- Respecter le droit d'auteur : pas de sprites, musiques ou polices sans licence libre ; créditer les ressources CC-BY.
- Chaque itération écrit ses traces dans `.claude/team/iterations/<date>-<sujet>/` : plan, captures, verdicts, rapport.
- Une boucle s'arrête dès que les juges valident, ou au bout de 3 tours. On montre alors à Haritiana ce qui reste.

## Mode économique (par défaut)
La limite d'utilisation hebdomadaire de Claude est la contrainte principale.
- Une itération = un seul sujet précis. Les gros chantiers sont découpés en petites itérations étalées sur la semaine.
- Le producteur code et teste lui-même les petits changements. On ne lance un agent que pour un regard extérieur (un juge) ou un travail vraiment séparé.
- Un seul juge par tour, choisi selon le sujet : judge-recruteur pour le contenu, art-director-judge pour le visuel, ux-ui-reviewer pour l'ergonomie. Les trois seulement pour une refonte.
- Tests : toujours `.claude/team/tests/run.sh` (≈ 5 min, `rapide` ≈ 1 min) au lieu d'écrire de nouveaux scripts. Lire les journaux `.log`, et seulement les captures utiles, en petit.
- Ne jamais relire tout `index.html` : chercher la zone concernée avec Grep et lire seulement ces lignes.
- 2 tours maximum en mode économique.

## Chantiers de design
Ordre : ui-ux-designer (recherche de références, skills de design, système de design et maquettes) → pixel-artist et motion-sound si besoin → web-dev → tests (`run.sh`) → art-director-judge (avec le critère « waouh ») et, pour une refonte, judge-recruteur.
