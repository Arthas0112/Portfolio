# Revue UX/UI — tour 2 (dernier tour)

Sources : `revue-ux-1.md`, `test-2.md`, `captures/2/` (captures relues : arrivée au panneau dans les 3 formats, bulle du lémurien, menu Options ordinateur et paysage, menu ouvert en jeu, intro portrait, nav classique ordinateur et portrait, « En bref » FR, fin portrait, marche et saut), `index.html` au commit `3a239dd`.

## Verdict : VALIDÉ

Au tour 1, j'avais posé deux conditions : U9 et m10. Les deux sont corrigées et vérifiées. Il ne reste aucun problème bloquant, majeur ou moyen. Les points ci-dessous sont mineurs : on les montre à Haritiana, mais ils n'empêchent pas la livraison.

## Contrôle des deux conditions du tour 1

| Point | Résultat | Preuve |
|---|---|---|
| U9 : bulles sur « E READ » et sur le panneau d'accueil | **Corrigé.** `toastHold()` (l. 671) retient toute bulle tant que la partie n'a pas commencé, que le joueur n'a pas bougé, que la session a moins de 6 s, qu'un panneau ou l'écran de fin est ouvert, ou qu'un objet non lu est à portée. Le lémurien n'apparaît qu'après la lecture du panneau d'accueil. `placeToast()` (l. 672) place la bulle sous la HUD, centrée, à un endroit fixe. À l'arrivée, « E READ », « HARITIANA » et la ligne de métier sont dégagés dans les 3 formats. | `desktop-arrivee-panneau`, `mobile-port-arrivee-panneau`, `mobile-land-arrivee-panneau`, `desktop-bulle-lemurien` |
| m10 : nom accessible du bouton son en EN portrait | **Corrigé.** Le bouton affiche « Sound ✓ » et s'annonce « Sound: on ». L'audit Lighthouse `label-content-name-mismatch` passe, et le score Accessibilité est de 100. | `mobile-01-intro-portrait`, `test-2` §4 |

Les mineurs du tour 1 sont aussi réglés : m9 (« Succès · 3/8 »), m11 côté couleurs (CV en doré plein, section active soulignée en menthe), U12 (bouton paysage en contour doré) et U16 (lien « ▶ Jouer » dans la nav).

## Grille de contrôle (tour 2)

| Point | État |
|---|---|
| Premier écran : qui, quoi, comment jouer | OK. « Hi, I'm Haritiana », poste visé, remote (UTC+3) ou relocalisation, commandes au clavier listées sur ordinateur. |
| CV sans jouer | OK dans les 3 formats : « My resume », « At a glance » et « Classic view » sont toujours visibles. |
| Clavier | OK : parcours 22/22. Le menu Options suit le modèle « disclosure » (`aria-expanded`, flèches, Échap avec retour du focus, Tab qui ferme le menu). |
| Tactile | OK. B1 reste corrigé de 40 à 900 ms d'appui. Pad à 44 px ou plus, état appuyé visible. |
| Manette | Absente (U10, mineur). |
| Panneaux : Échap, clic extérieur, focus | OK partout, y compris le menu Options. |
| Classique et bilingue | OK, à une coquille près (m16). |
| Contraste ≥ 4,5:1 | OK sur le HTML. Le texte dessiné sur le canvas n'est pas concerné par la règle, mais voir m17. |
| Textes alternatifs | OK. |
| prefers-reduced-motion | OK (l. 130, 202, 204, 307 ; parallaxe et bulles sans transition). |
| Son | OK : musique coupée par défaut. Bouton visible en portrait, menu Options sur ordinateur et en paysage. Choix conservés. |

---

## Problèmes restants, classés (tous mineurs)

**m14. Paysage : le menu Options reste ouvert pendant qu'on joue au pad et cache le héros** — agent : **web-dev**
Constat : `mobile-13`. Le menu (200×216 px) couvre le centre de la scène tant que le doigt reste posé. Il ne se ferme qu'au `click` synthétique, donc au relâchement.
Correction : fermer le menu sur `pointerdown` en dehors de `#opt`, au lieu de `click`, avec `document.addEventListener('pointerdown', e => { if (!opt.contains(e.target)) closeOpt(); }, true)`. Ajouter aussi la fermeture du menu au début de chaque appui sur le pad.

**m13. La bulle « A lemur joins you! » ne reste que 0,8 s** — agent : **web-dev**
Constat : `toast()` (l. 671) appelle `toastShow()` directement, même si une bulle est encore affichée. La bulle de succès, lancée 700 ms plus tard, écrase donc la première.
Correction : dans `toast`, mettre aussi le message en file quand une bulle est affichée. Remplacer la condition par `if(!now&&(toastHold()||toastT>0))`. La boucle de `update` (l. 819) videra déjà la file.

**m16. FR : « Malagasy (natif) » dans « En bref »** — agent : **copywriter-recruteur**
Constat : `desktop-08-en-bref`, l. 554. C'est un mot anglais dans le texte français. Les deux versions n'ont donc pas la même qualité.
Correction : écrire `fr:'Malgache (langue maternelle), français (courant), anglais professionnel (certification TESOL/TEFL)'`. En EN, on peut mettre `Malagasy (native)`.

**m6 (suite). La bulle du villageois passe sous le héros et recouvre le panneau « LEVEL 1 · MY CRAFTS »** — agents : **game-designer** (placement), puis **web-dev**
Constat : `desktop-03-marche-saut`. « Salama! We… » est coupée par le sprite du héros quand il saute, et elle cache le haut du panneau de niveau.
Correction : dessiner les bulles des PNJ après le héros dans la boucle de rendu. Décaler aussi le villageois d'environ 120 px à gauche du panneau de niveau, ou placer sa bulle au-dessus du panneau (`y` plus petit que le haut du panneau).

**m17. En portrait, la ligne « FULL-STACK · DESIGN · GAME » du panneau d'accueil est très petite** — agent : **web-dev**
Constat : `mobile-port-arrivee-panneau`. La police fait environ 6 px à l'écran, en brun sur bois, et reste difficile à lire. Ce texte est la première information sur le métier dans le jeu.
Correction : sous 500 px de largeur de scène, passer cette ligne à au moins 9 px réels (ou n'y mettre que « FULL-STACK »). Renforcer aussi le contraste : texte `#2A1608` sur un bandeau plus clair `#E9C58F`.

**m15. Le lien « ▶ Jouer » du mode classique laisse le focus sur `body`** — agent : **web-dev**
Correction : mettre `tabindex="-1"` sur `#wrapgame`. Au clic sur le lien, donner le focus au bouton « Jouer » (ou « Continuer ») de l'intro s'il est visible, sinon au canvas.

**m11 (suite). Nav classique en portrait : 3 pastilles sur 7 hors écran** — agent : **web-dev**
Le fondu à droite suffit pour cette itération. Plus tard : en portrait, sortir « My resume » de la ligne qui défile (bouton plein largeur au-dessus), pour que la nav ne compte plus que 6 pastilles.

**Menu Options ouvert au-dessus de l'intro (ordinateur)** — agent : **web-dev**, très mineur
`desktop-10-menu-options` : le menu cache une partie de la phrase d'accroche. Il ne s'ouvre qu'à la demande et se ferme facilement, donc c'est acceptable. Si on veut l'éviter : aligner le menu à droite (`right:0`), il recouvrira alors surtout la HUD.

**U10 manette (web-dev), m12 SVG sans dimensions (perf-seo), m3 et m8 (choix de langue, à confirmer avec Haritiana)** : inchangés.

## Ce qui a nettement progressé depuis le tour 0
- Première impression propre : on arrive devant « HARITIANA » et « E READ » sans aucune bulle parasite. Le lémurien vient ensuite récompenser la première lecture.
- La barre d'en-tête est plus calme grâce au menu Options. Les trois actions pour recruteur (CV, En bref, Mode classique) restent au premier plan.
- La nav du mode classique distingue clairement l'action (CV), le repère (section active) et le retour au jeu.
- Accessibilité stable : Lighthouse 100, 22/22 au clavier, modales homogènes.

## Résumé (6 lignes)
1. Verdict : **VALIDÉ**. Aucun problème bloquant, majeur ou moyen.
2. Les deux conditions du tour 1 sont corrigées : U9 (bulles retenues tant que le panneau d'accueil n'est pas lu, lémurien après la lecture, bulle fixe sous la HUD) et m10 (« Sound ✓ », audit OK).
3. web-dev : menu Options qui reste ouvert sur le héros pendant l'appui sur le pad en paysage (m14, fermer sur `pointerdown`), bulle du lémurien écrasée au bout de 0,8 s (m13, mettre en file si `toastT>0`).
4. copywriter : « Malagasy (natif) » dans « En bref » FR, à remplacer par « Malgache (langue maternelle) » (m16).
5. game-designer puis web-dev : bulle du villageois sous le héros et sur le panneau de niveau (m6), ligne de métier trop petite en portrait (m17).
6. Très mineurs : focus après « ▶ Jouer » (m15), nav portrait qui défile (m11), manette, SVG, choix de langue. À montrer à Haritiana.
