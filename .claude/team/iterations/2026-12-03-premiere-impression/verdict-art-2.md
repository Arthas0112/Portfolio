# Verdict direction artistique — tour 2 (dernier tour)

Sources : `test-2.md`, `captures/2/` comparées à `captures/1/` et `captures/0/`, `git diff 1b6ef41 HEAD -- index.html` (commit `3a239dd`).
Réserve : Google Fonts toujours bloqué sur les captures. Je juge la forme (bords, ombres, rayons, hiérarchie), pas le dessin des lettres.

## Notes

| Critère | T0 | T1 | **T2** | Constat |
|---|---|---|---|---|
| Cohérence avec le pixel art | 3 | 4 | **4/5** | Les derniers écarts sont corrigés : `.stbtn` passe à 4 px avec une ombre dure de 3 px, la HUD compacte à 3 px. Le menu Options reprend exactement la grammaire (bord de 3 px, ombre `6px 6px 0`, état ouvert doré). La nav du mode classique gagne une pastille active soulignée en menthe et un « ▶ Play » en tirets, comme les actions secondaires de l'écran de fin. Le lémurien apparaît en fondu, sans rupture de style. Reste : les cartes « Infos pratiques » de « En bref » (liseré coloré à gauche, coins arrondis doux, sans ombre dure) sont le dernier composant qui ne parle pas la même langue que le reste. |
| Rendu fait main | 3 | 3 | **4/5** | Les deux signaux « gabarit/IA » du tour 1 ont disparu : le crédit SpriteCook est passé dans le pied de page, intégré à une phrase qui met en avant le moteur écrit à la main, et la barre du haut est passée de 8 à 5 boutons sur ordinateur. Sous la scène, il n'y a plus rien, et c'est mieux. Les cartes à liseré de « En bref » gardent un petit air de tableau de bord SaaS, mais elles ne sont plus en première vue. |
| Lisibilité et hiérarchie | 3 | 3 | **4/5** | Sur ordinateur, on lit en 5 secondes : nom, FR, Options, En bref, CV en or, Mode classique, puis une carte d'intro avec « Play » seul en vert. En portrait, « Switch to landscape » est en contour et ne concurrence plus « Play ». Le CV en or plein et la pastille active en menthe ne se confondent plus en mode classique. À l'arrivée au premier panneau, « E READ » est dégagé et le panneau ne porte plus que le nom et une ligne. Restes : en portrait, la nav du mode classique déborde (3 pastilles sur 7 hors écran) et deux boutons en contour doré se répondent (« My resume » en haut, « Switch to landscape » en bas). |
| Animations et parallaxe | 3 | 3 | **4/5** | Le défaut principal est réglé : aucune bulle pendant les premières secondes ni devant le premier panneau, puis des bulles placées à un endroit fixe sous la HUD, qui ne couvrent plus le héros. Le lémurien entre en fondu après la lecture du panneau d'accueil : c'est une bonne mise en scène. Défauts mineurs restants : la bulle « A lemur joins you! » est remplacée au bout de 0,8 s (m13) ; la bulle du villageois dessinée sur le canvas passe encore sous le héros quand il saute (`desktop-03`) ; en paysage, le menu Options couvre le héros tant que le doigt reste sur le pad (m14) ; sur `desktop-04-panneau-1`, une bulle reste visible derrière le voile du panneau. |
| Quantité de texte | 3 | 3 | **4/5** | Les sous-titres des choix secondaires de l'intro ont disparu. La ligne « Avance pour explorer » du panneau d'accueil aussi. « Succès · 3/8 » remplace la répétition. « En bref » est recentré sur le développement, avec une ligne de poste nette. Le pitch reste à 4 lignes et la carte de visite à 4 cartes, dont une orpheline sur la 2e ligne : on peut encore réduire. |

## Verdict : **VALIDÉ**

Les cinq notes sont à 4. Le tester ne signale aucun bug bloquant ni majeur : B1 et M4 sont corrigés au vrai toucher. En trois tours, l'interface est passée d'une surface « SaaS » posée sur un jeu à une interface qui partage la grammaire du monde (bords pleins, ombres dures, tirets pour l'inactif), avec une entrée en jeu calme et lisible. Ce qui reste relève du polissage, pas de la première impression.

## Pour un prochain chantier (non bloquant)

1. **motion-sound + game-designer** : file des bulles. Une bulle affichée doit rester 2,6 s avant d'être remplacée, en mettant en file au lieu d'écraser (m13). Vider ou masquer la bulle à l'ouverture d'un panneau. Ancrer la bulle du villageois au-dessus de sa tête, dessinée après le héros ou décalée pour ne jamais passer dessous.
2. **web-dev** : fermer le menu Options au `pointerdown` hors du menu, pas au `click`, pour qu'il ne couvre plus le héros en paysage (m14).
3. **web-dev + ux-ui-reviewer** : cartes « Infos pratiques » de « En bref ». Remplacer le liseré coloré par la grammaire du site (bord plein de 2 px, coins de 3 à 4 px, ombre dure `3px 3px 0 #0B0914`, couleur seulement sur l'étiquette). Passer à 2 × 2 pour supprimer la carte orpheline. En FR, écrire « malgache (langue maternelle) ».
4. **web-dev** : nav du mode classique en portrait. Passer sur 2 lignes (CV et ▶ Rejouer sur la première, les 5 sections sur la seconde) au lieu du défilement horizontal (m11). Toujours en portrait, donner à « Passer en paysage » un contour neutre pour garder l'or au seul CV.
5. **pixel-artist** : le sous-titre « FULL-STACK · DESIGN · GAME » du panneau d'accueil, en 8 px avec un contour `#E9B57E` presque de la couleur du bois, reste flou, surtout en portrait. Le graver en 1 px plus foncé, sans contour clair, ou le passer à 10 px.
