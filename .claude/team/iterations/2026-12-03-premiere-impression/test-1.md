# Test — tour 1 (après corrections)

Date : 2026-12-03 · Branche `equipe/iteration-1` · commit testé `6f3ba4b` (+ `4a0e0ef`, .gitignore seul) · Serveur local `python3 -m http.server 8080`
Navigateur : Google Chrome (`/usr/bin/google-chrome`, Playwright, headless). Google Fonts et GoatCounter sont bloqués par l'environnement (voir « Bruit d'environnement »).
Captures : `captures/1/` (mêmes noms qu'au tour 0 pour les mêmes écrans, plus `mobile-10-fin-portrait.png` et `mobile-11-fin-paysage.png`).

Méthode : même méthode qu'au tour 0, avec une différence. Pour suivre l'état du jeu (position du héros, objet proche, lieux trouvés), le script de test ajoute à la volée, dans la réponse HTTP, une ligne qui expose ces variables en lecture (`window.__T`). Le dépôt n'est pas modifié. Le tactile est simulé avec de vrais événements `touchStart`/`touchEnd` envoyés par CDP, le doigt restant posé 60 à 900 ms comme sur un vrai téléphone. Pour comparer avec l'avant, l'état d'avant le tour 1 (`ac7952a`) a été servi sur le port 8081.

## Verdict rapide

Les corrections du tour 1 marchent sur ordinateur : parcours complet de 22/22 au clavier, écran de fin entièrement visible, Échap, clic extérieur, « Recommencer », focus, `h1`/`main`/lien d'évitement, `inert`, ligne de poste FR/EN, ordre du mode classique et pastille active. Lighthouse mobile : Accessibilité 100 (98 au tour 0).

**Un bug bloquant sur mobile : le bouton E du pad tactile ouvre le panneau puis le referme aussitôt.** Sur un vrai téléphone, on ne peut donc lire aucun panneau, coffre ni drapeau, ni en portrait ni en paysage. En portrait, c'est une régression du tour 1. En paysage, le bug existait déjà au tour 0 mais n'avait pas été vu : le test du tour 0 utilisait `page.tap()`, qui envoie l'appui et le relâchement dans la même image et masque le problème.

## Mesures

| Mesure | 1280×720 | 390×844 | 844×390 |
|---|---|---|---|
| First Contentful Paint (local) | 220 ms (236) | 192 ms (244) | 236 ms (184) |
| DOMContentLoaded / load | 176 / 283 ms | 102 / 258 ms | 272 / 335 ms |
| Ressources au démarrage | 74 · 580 Ko + HTML 159 Ko | 74 · 576 Ko | 75 · 581 Ko |
| Images/s en marche (rAF sur 3 s) | 60, pire frame 17 ms* | 60, pire frame 17 ms | 60, pire frame 17 ms |
| Images/s sur l'écran de fin | 60, pire frame 17 ms | — | — |

Les valeurs entre parenthèses sont celles du tour 0.
\* Le premier passage a donné une image isolée à 50 ms, juste après « Jouer », pendant le chargement des sprites restants. Le second passage était à 17 ms. Aucune chute visible.

Le HTML passe de 154 à 159 Ko. `sprites/sun.webp` passe de 2,5 Ko à 0,4 Ko.

**Lighthouse 13 (mobile, local, 3 passages)** : Performance **92 / 98 / 99** (médiane 98, comme au tour 0) · Accessibilité **100** (98) · Bonnes pratiques **96** (96) · SEO **100** (100).
Médiane : FCP 1,6 s · LCP 1,6 s · TBT 40 à 340 ms selon le passage (instable : le travail du fil principal est dominé par le moteur du jeu) · CLS 0 · poids total 852 Kio (923).
Audits en échec ou à surveiller :
- `landmark-one-main` est corrigé.
- `label-content-name-mismatch` : voir m10.
- `unsized-images` : `img/nona-archi.svg` n'a ni `width` ni `height`.
- `forced-reflow-insight` : 61 ms de reflow forcé, à la ligne 901 de `index.html`.
- `errors-in-console` : GoatCounter, lié à l'environnement.

Parcours complet au clavier (ordinateur) : 22/22 lieux, 11/22 commits, 0/6 bugs écrasés, en 1 min 04. Les succès Explorateur, Ami lémurien et Speedrunner se sont débloqués.

## Suivi des bugs du tour 0

| Tour 0 | État au tour 1 | Preuve |
|---|---|---|
| M1 Écran de fin tronqué et déjà défilé | **Corrigé** sur ordinateur et en paysage. **Partiel en portrait** (voir M4) | `desktop-05-fin-niveau.png`, `mobile-11-fin-paysage.png`, `mobile-10-fin-portrait.png` |
| M2 Pas de `<h1>` ni `<main>` | **Corrigé** : 1 `h1` (« HARITIANA, développeur full-stack et designer », dont la fin est réservée aux lecteurs d'écran), 1 `main`, 1 `header`, lien d'évitement visible au premier Tab (top 8 px) | `desktop-01-intro.png` |
| M3 Barre d'outils coupée en portrait | **Corrigé** : 2 lignes, tout est visible en FR comme en EN. « Personnage » est masqué en portrait, mais le bouton C reste dans la scène | `mobile-01-intro-portrait.png` |
| M3 bis Nav du mode classique coupée en portrait | **Amélioré** : le bouton CV est visible (placé en premier) et un fondu à droite signale le défilement. « Journey » et « Contact » restent hors écran au départ (voir m11) | `mobile-05-classique-en-portrait.png` |
| m1 « 21 lieux » | **Corrigé** : « Découvrir les 22 lieux » / « Discover all 22 places » | — |
| m2 `#loadtxt` non traduit | **Corrigé** : « Chargement du monde » / « Loading the world » suit la langue | — |
| m3 Meta description en FR quand on passe en EN | Inchangé (sans effet sur le partage) | — |
| m4 Mauvaise pastille active | **Corrigé** : Nona, puis Projects, Crafts, Journey et Contact s'activent bien en cliquant | `desktop-06-classique-en.png` |
| m5 Bulle de succès sur le bouton C en portrait | **Non reproduit** | `mobile-03-pad-marche-portrait.png` |
| m6 Texte du panneau d'accueil masqué | **Toujours présent** (voir m6) | `desktop-03-marche-saut.png`, `mobile-07-jeu-paysage.png` |
| m7 « Lire plus » sans troncature | **Faux positif au tour 0** : le bouton affiche 2 paragraphes masqués (229 → 451 caractères). Ce n'est pas un bug | `mobile-08-panneau-paysage.png` |
| m8 Langue selon le navigateur | Inchangé, choix produit à confirmer | `desktop-01-intro.png`, `desktop-07-intro-fr.png` |

## Bugs

### Bloquant

**B1. Mobile : le bouton E du pad ouvre puis referme aussitôt le panneau.** C'est une régression en portrait. En paysage, le bug existait déjà au tour 0.
- Reproduction (portrait 390×844 ou paysage 844×390, écran tactile) : lancer le jeu, marcher jusqu'au panneau d'accueil (l'étiquette « E READ » s'affiche), puis toucher E normalement (le doigt reste posé 120 ms). Le panneau ne s'affiche pas.
- Trace mesurée (MutationObserver et écouteur `click` en capture) : `panel hidden=false` → `click` sur `#panel` → `panel hidden=true`, soit environ 3 ms après le relâchement du doigt. Le panneau s'ouvre bien au `pointerdown`, à l'image suivante. Au relâchement, le navigateur génère un `click` à l'endroit du doigt. Le pad est alors `inert` et sous la surcouche fixe : le clic tombe sur le fond `#panel`, et le gestionnaire `panel.addEventListener('click', e => { if (e.target === panel) closePanel(); })` (ligne 700) referme le panneau.
- Comparaison avec l'avant (`ac7952a`, même scénario) :

| | avant tour 1 | tour 1 |
|---|---|---|
| Portrait 390×844 | s'ouvre (le clic tombait sur `.card`) | **se referme** (clic sur `#panel`) |
| Paysage 844×390 | **se referme** (clic sur `#panel`) | **se referme** |

- Le bug ne se voit pas avec `page.tap()` de Playwright : appui et relâchement arrivent avant l'image suivante, donc le clic part avant l'ouverture du panneau. Seule une durée d'appui inférieure à une image (16 ms) fonctionne, ce qui n'arrive pas avec un doigt.
- Impact : sur téléphone, le jeu ne montre aucun contenu. Il ne reste que l'écran de fin (inaccessible sans les panneaux), « En bref » et le mode classique.
- Piste à vérifier par le développeur (non corrigée ici) : ignorer le clic de fond qui suit de près l'ouverture au tactile, ou appeler `preventDefault()` sur le `click` du bouton E.
- Captures : `mobile-04-panneau-portrait.png` et `mobile-08-panneau-paysage.png`. Ces captures ont été obtenues en contournant le bug avec `page.tap()`. Elles montrent le panneau tel qu'il devrait apparaître.

### Majeur

**M4. Portrait : la 4e statistique de l'écran de fin sort de la fenêtre.**
- Reproduction : 390×844, finir le niveau (ou ouvrir l'écran de fin).
- Constat : la grille `.nums` reste sur 4 colonnes. La tuile « temps de jeu » occupe x = 311 à 396 px alors que le `<dialog>` est coupé à 371 px. En FR, on lit « 00:0 » et « temps d… » ; en EN, le bord droit de la tuile « play time · best » est coupé. Le reste de l'écran tient bien en hauteur (88 à 756 px sur 844), et les 4 boutons sont visibles.
- C'est le seul point du critère « écran de fin entièrement visible dans les 3 tailles » qui n'est pas tenu. En paysage (34 à 356 sur 390 px) et sur ordinateur (88 à 633 sur 720 px), l'écran est entier.
- Capture : `mobile-10-fin-portrait.png` (tuile de droite sans bord droit).

### Mineur

**m6. Le texte du panneau d'accueil est encore masqué au démarrage** (inchangé). Sur ordinateur, la bulle du villageois (« Salama! We… to the ») passe sous le héros, et la bulle « Achievement unlocked: Lemur friend » couvre le haut du panneau en bois. En portrait et en paysage, « A lemur joins you! » couvre « FULL-STACK · DESIGN » sur le panneau. Captures : `desktop-03-marche-saut.png`, `mobile-03-pad-marche-portrait.png`, `mobile-07-jeu-paysage.png`.

**m9. « Achievements · 3 of 8 achievements » répète le mot.** En FR : « Succès · 3 succès sur 8 ». Clés `achTitle` + `achCount`. Capture : `desktop-05-fin-niveau.png`.

**m10. Le nom accessible du bouton son en portrait ne contient pas le texte visible.** Le bouton affiche « SFX ✓ » alors que son `aria-label` est « Sound: on » (WCAG 2.5.3, audit Lighthouse `label-content-name-mismatch`). Un utilisateur de commande vocale qui dit « SFX » ne le trouve pas. « Music ✕ » passe, car le mot « Music » figure dans l'étiquette. Capture : `mobile-01-intro-portrait.png`.

**m11. Nav du mode classique en portrait : deux pastilles dorées côte à côte.** « My resume » est placé en premier, avec le même style doré que la pastille active « Nona ». On ne sait pas laquelle est la section en cours. « Journey » et « Contact » commencent hors écran (x = 360 à 539 px pour 390 px). Le fondu à droite (masque 85 %) et la lettre « J » coupée suggèrent le défilement, mais discrètement. Même ambiguïté de couleur sur ordinateur : « Nona » active et « My resume » ont le même cadre doré (`desktop-06-classique-en.png`). Capture : `mobile-05-classique-en-portrait.png`.

**m12. `img/nona-archi.svg` n'a pas de dimensions** (`width`/`height`). C'est sans effet sur le CLS mesuré (0), mais Lighthouse le signale.

**m3, m8** : inchangés (voir le tableau de suivi).

## Vérifications demandées

1. **Écran de fin** : il s'ouvre au moment où l'on ferme le 22e panneau, dans un `<dialog>` modal. Le focus va sur « Contact me / Me contacter » sans faire défiler la fenêtre (`scrollTop` 0). Échap le ferme, le focus va sur le canvas et le jeu reprend (`paused` false). Le clic ou le toucher à l'extérieur le ferme. « Continuer à explorer » le ferme. « Recommencer » remet le jeu à 0/22, le héros revient à x = 120 et le jeu reste jouable (le héros avance de 93 px en 0,5 s). Il est entièrement visible sur ordinateur et en paysage ; en portrait, il manque la 4e tuile (M4).
2. **Sauvegarde locale** : après rechargement, le jeu affiche « Continue · 22/22 » et le héros reprend à x = 7161 ; l'écran de fin ne se rouvre pas. « Continue · 21/22 » est bien repris en portrait comme en paysage. Le son, la musique et la langue sont conservés.
3. **Barre d'outils en portrait** : FR, Son, Musique, Mon CV, En bref et Mode classique sont tous visibles, en 44 px de haut, sur 2 lignes (bandeau de 116 px). « Plein écran » et « Personnage » sont masqués volontairement. Nav du mode classique : voir m11.
4. **Pad en paysage** : le pad est ancré à la zone de jeu (`position:absolute`). Une fois défilé vers le mode classique, il est hors écran (bas du pad à −10 px) et ne recouvre plus rien. En portrait, il est dans le flux. L'état appuyé est visible : classe `dn`, décalage de 2 px et bord clair (voir `mobile-03`). Le fond ne change pas de couleur.
5. **h1 / main / lien d'évitement** : présents. `inert` vaut true sur `header`, `#classique`, `.skip` et `#pad` pendant chacun des 24 panneaux (22 lieux, plus le sac et l'appareil photo), et revient à false après fermeture. La visionneuse rend `main` inert. Le focus va sur « Fermer » à l'ouverture d'un panneau et revient au bouton de la galerie à la fermeture de la visionneuse.
6. **Textes** :
   - Intro : « Développeur full-stack (React Native · NestJS) et designer — ouvert au CDI en remote (UTC+3) ou avec relocalisation », et la version EN équivalente.
   - Ligne de poste en tête du mode classique : présente en FR et en EN.
   - Ordre du mode classique : Nona > Projets > Métiers (« Dev puis design ») > Parcours > Infos pratiques > Contact.
   - Pastille active : correcte.
   - Nombre de lieux : « 22 lieux » partout.
   - Recherche de mots de l'autre langue : rien en EN hors noms propres. En FR, il ne reste que des termes techniques (« React Native », « superadmin », « Google Play »).
7. **Régressions** :
   - Clavier (flèches, Espace maintenu pour un saut haut, E, Échap, C) : OK.
   - Les deux coffres en hauteur (x = 3815 et 4595) sont atteignables en sautant.
   - Langue, son et musique : OK, avec `aria-pressed` et sauvegarde.
   - « En bref » : OK, Échap ferme et le focus revient sur `#quickTop`.
   - Galerie : 10 images, flèche droite, Échap.
   - PDF : `cv/Haritiana_Ranaivojaona_CV.pdf` (200, application/pdf, 78 Ko) et `cv/Haritiana_Ranaivojaona_Resume.pdf` (200, application/pdf, 77 Ko).
   - Liens locaux : 52 vérifiés, 0 cassé, 0 image cassée. Toutes les ancres existent.
   - Débordement horizontal de page : 0 dans les 3 tailles.
   - **Régression : B1 (tactile, E en portrait).**

## Bruit d'environnement (non imputable au site)
- `https://gc.zgo.at/count.js` : `net::ERR_TUNNEL_CONNECTION_FAILED`, qui produit les seules erreurs console (« Failed to load resource »).
- `https://fonts.googleapis.com/css2?...` : `net::ERR_BLOCKED_BY_ORB`, d'où les polices de secours sur les captures.
- Aucun avertissement console. Aucune exception JS (`pageerror`) dans les 9 sessions. Aucune réponse HTTP 4xx ou 5xx locale.
- Liens externes (GitHub, LinkedIn, nona.razone.mg, autohub.mg, Play Store, App Store, 3r-studio.netlify.app) non vérifiés, car le réseau est bloqué.

## Captures (`captures/1/`)
| Fichier | Étape |
|---|---|
| desktop-01-intro.png | Intro 1280×720 EN, ligne de poste |
| desktop-03-marche-saut.png | Marche et saut, bulles sur le panneau (m6) |
| desktop-04-panneau-1.png | Panneau d'accueil |
| desktop-04-panneau-3.png | Kiosque Design Adobe, galerie et compétences |
| desktop-05-fin-niveau.png | Écran de fin entier, focus sur « Contact me » (M1 corrigé, m9) |
| desktop-06-classique-en.png | Mode classique EN : Nona en premier, pastille active correcte (m11) |
| desktop-06-classique-fr.png | Mode classique après passage en FR |
| desktop-07-intro-fr.png | Intro avec la locale fr-FR |
| desktop-08-en-bref.png | Fenêtre « En bref » |
| desktop-09-son-coupe.png | Son coupé, musique activée |
| mobile-01-intro-portrait.png | Intro 390×844, barre d'outils sur 2 lignes (M3 corrigé, m10) |
| mobile-03-pad-marche-portrait.png | Marche au pad, ▶ en état appuyé |
| mobile-04-panneau-portrait.png | Panneau en portrait (obtenu en contournant B1) |
| mobile-05-classique-en-portrait.png | Mode classique en portrait, nav avec CV (m11) |
| mobile-06-intro-paysage.png | Intro 844×390 |
| mobile-07-jeu-paysage.png | Jeu en paysage, pad ancré, ▶ appuyé |
| mobile-08-panneau-paysage.png | Panneau en paysage (obtenu en contournant B1) |
| mobile-09-classique-paysage.png | Mode classique en paysage, sans le pad |
| mobile-10-fin-portrait.png | Écran de fin en portrait, 4e tuile coupée (M4) |
| mobile-11-fin-paysage.png | Écran de fin en paysage, entier |

`desktop-02-jeu-demarre.png` et `desktop-04-panneau-2.png` du tour 0 n'ont pas été refaites, pour rester à 20 captures ; ces écrans n'ont pas changé.

## Correctifs après test-1 (producteur)
- B1 corrigé : le fond de `#panel` ne ferme le panneau que si l'appui a commencé sur le fond, plus de 400 ms après l'ouverture. Vérifié par la reproduction tactile (390×844 et 844×390) : le panneau reste ouvert ; le clic souris à l'extérieur ferme toujours.
- M4 corrigé : `.endd .nums` repasse sur 2 colonnes sous 560 px (la règle à 4 colonnes l'écrasait). Les 4 tuiles tiennent dans 390 px.
