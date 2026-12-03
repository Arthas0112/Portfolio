# Test — tour 0 (état initial)

Date : 2026-12-03 · Branche `equipe/iteration-1` · Serveur local `python3 -m http.server 8080`
Navigateur : Google Chrome (Playwright, headless). Réseau externe bloqué : Google Fonts et GoatCounter échouent forcément (voir « Bruit d'environnement »).
Captures : `captures/0/`

## Verdict rapide

Aucun bug bloquant. Le parcours complet marche au clavier : intro, marche, saut, 22 lieux sur 22 ouverts, écran de fin, mode classique, langue, son, musique. Sur mobile, la croix directionnelle marche en portrait comme en paysage. Aucune erreur JS, aucune ressource locale en 404, les deux PDF du CV répondent en 200. Il reste 3 bugs majeurs (écran de fin coupé, absence de `<h1>`/`<main>`, barre d'outils mobile tronquée) et plusieurs bugs mineurs.

## Mesures

| Mesure | 1280×720 | 390×844 | 844×390 |
|---|---|---|---|
| First Contentful Paint (local, Playwright) | 236 ms | 244 ms | 184 ms |
| LCP (local) | 236 ms | 244 ms | — |
| DOMContentLoaded / load | 209 / 292 ms | 210 / 264 ms | 222 / 270 ms |
| Ressources chargées au démarrage | 73 · 637 Ko (656 Ko transférés) + HTML 154 Ko | idem | 84 · 692 Ko |
| Images/s en jeu (rAF sur 3 s) | 60, pire frame 17 ms | 60, pire frame 17 ms | 60, pire frame 17 ms |
| Images/s sur l'écran de fin | 60 | — | — |

Ressources les plus lourdes au démarrage : `sprites/bg-jungle.webp` 89 Ko, `bg-sky.webp` 36 Ko, `bg-mount.webp` 28 Ko, `nona.webp` 25 Ko, `icons.webp` 25 Ko. Les deux vidéos MP4 (environ 4 Mo chacune) ne se chargent pas au démarrage, seuls leurs posters sont chargés. C'est bien.

**Lighthouse 13 (mobile, local, sans polices externes ni GoatCounter)** : Performance **98** · Accessibilité **98** · Bonnes pratiques **96** · SEO **100**.
FCP 1,6 s · LCP 1,6 s · TBT 150 ms · CLS 0,001 · Speed Index 1,6 s · TTI 2,0 s · poids total 923 Kio.
Audits en échec : `landmark-one-main` (pas de `<main>`), `errors-in-console` (requête GoatCounter bloquée, liée à l'environnement).
Ces scores sont un peu optimistes, car Google Fonts n'a pas pu se charger. En production, la feuille de style de polices est chargée en `media="print"` puis basculée : elle ne devrait pas bloquer le rendu.

Parcours complet au clavier (desktop) : 22/22 lieux, 20/22 commits, 6/6 bugs écrasés, en 2 min 17 de jeu. Les succès Explorateur, Débogueur, Ami lémurien et Speedrunner se sont débloqués.

## Bugs

### Bloquant
Aucun.

### Majeur

**M1. L'écran de fin est tronqué et s'ouvre déjà défilé vers le bas.**
- Reproduction : en 1280×720, ouvrir les 22 lieux. La fenêtre « Portfolio exploré à 100 % » s'ouvre.
- Constat : le badge « 100% » et l'étiquette « Game complete » sont coupés en haut de la carte. La carte est limitée à la hauteur de la scène et non à celle de la fenêtre. Le focus mis sur « Continuer à explorer » fait défiler la carte jusqu'en bas. Le premier regard tombe donc sur une carte coupée, au moment le plus valorisant du parcours.
- En 844×390 (paysage), il ne reste que 198 px de zone visible pour 393 px de contenu (mesure en ouvrant `#end` sans les statistiques ; ce sera pire une fois les statistiques remplies).
- Cause probable : `#end{position:fixed}` est placé dans `#stage`. Si un ancêtre a un `transform` ou un `contain`, `fixed` devient relatif à cet ancêtre. Le `max-height:calc(100vh - 32px)` de `.card` ne protège alors plus rien.
- Capture : `desktop-05-fin-niveau.png`

**M2. Aucun `<h1>` ni landmark `<main>` sur la page.**
- Reproduction : `document.querySelectorAll('h1').length` renvoie 0. Lighthouse signale `landmark-one-main`.
- Impact : SEO (aucun titre principal indexable : le « Bonjour, je suis Haritiana » de l'intro est un `h2` dans une surcouche) et navigation au lecteur d'écran.
- Capture : `desktop-01-intro.png`

**M3. En portrait (390×844), la barre d'outils du haut est coupée.**
- Reproduction : ouvrir la page en 390×844.
- Constat : seuls « Resume », « FR » et « Sound: on » sont visibles. « Musique », « Plein écran », « Personnage », « En bref » et « Mode classique » sont hors écran (`.tools` en `overflow-x:auto` avec la barre de défilement masquée). Le bord de « Mu… » est coupé net, et le dégradé de masque est trop discret pour signaler un défilement. Un recruteur sur téléphone ne voit ni « En bref » ni « Mode classique » dans le bandeau.
- Le même problème touche la nav du mode classique en portrait : « Con… » est coupé, et le bouton CV, à droite, est invisible.
- Captures : `mobile-01-intro-portrait.png`, `mobile-03-pad-marche-portrait.png`, `mobile-05-classique-en-portrait.png`

### Mineur

**m1. Le texte du succès Explorateur contredit le compteur.**
- « Découvrir les 21 lieux » / « Discover all 21 places » (lignes 403 et 431), alors que le jeu compte 22 lieux (XP 22/22). Le compteur 22/22 s'affiche juste à côté sur l'écran de fin.
- Capture : `desktop-05-fin-niveau.png`

**m2. Le texte de chargement n'est pas traduit.**
- Après le passage en anglais, le nœud « Chargement du monde 100% » (`#loadtxt`) reste en français. Il est détecté comme visible dans l'arbre DOM, et Playwright le voit encore en EN.
- Reproduction : locale fr-FR, cliquer sur `#langBtn`, puis lire `#loadtxt`.

**m3. La meta description et le `og:` restent en français quand la langue passe en anglais.**
- Le `document.title` est bien traduit. La meta description reste « Portfolio jouable de Haritiana… ». C'est sans effet sur le partage social (statique), mais à noter si un rendu EN est servi.

**m4. Mauvais onglet actif dans la nav du mode classique.**
- Reproduction : 1280×720, cliquer sur « Mode classique » ou aller sur `#classique`.
- Constat : le haut de la section (« Niveau 1 · Métiers ») est à l'écran, mais c'est la pastille « Contact » qui est surlignée.
- Capture : `desktop-06-classique-en.png`

**m5. Une bulle de succès chevauche le bouton C en portrait.**
- Reproduction : 390×844, lancer le jeu, avancer de 2 s. La bulle « Achievement unlocked: Lemur friend » passe sous le bouton « C » de la scène.
- Capture : `mobile-03-pad-marche-portrait.png`

**m6. Le texte du panneau d'accueil est masqué par le héros et la bulle.**
- Au démarrage, le héros et la bulle de succès cachent la ligne « WALK RIGHT TO EXPLORE → » du panneau en bois.
- Captures : `desktop-03-marche-saut.png`, `mobile-03-pad-marche-portrait.png`

**m7. « Lire plus » apparaît alors que le texte n'est pas tronqué.**
- En paysage, le panneau d'accueil affiche le texte en entier et propose quand même « Read more ».
- Capture : `mobile-08-panneau-paysage.png`

**m8. La langue par défaut suit la langue du navigateur.**
- Avec un Chrome en en-US, le site s'ouvre en anglais. Avec la locale fr-FR, il s'ouvre en français. C'est cohérent avec la cible (recruteurs à l'étranger), mais à confirmer avec Haritiana. Le choix est bien mémorisé au rechargement.
- Captures : `desktop-01-intro.png` (EN), `desktop-07-intro-fr.png` (FR)

## Ce qui marche (vérifié)
- Touches : flèches, A/D/Q, Espace/↑/W/Z pour sauter, E/Entrée pour interagir, Échap pour fermer le panneau et l'écran de fin, C pour la fiche personnage.
- Les 22 panneaux, coffres et drapeaux s'ouvrent et se ferment. Exemples : Haritiana, Sac à dos (CV), Design Adobe, Photographe, Monteur vidéo, Frontend, Mobile, Backend, Game dev, Nona, Creative studio, BFF et microservices, Autohub, 3R Studio, MiaraDia, Bug Runner, les 4 drapeaux du parcours, Contact.
- Pad tactile (◀ ▶ E Saut, 64×64 px) fonctionnel en portrait et en paysage. Le bouton ✕ du panneau se touche bien. En paysage, le panneau tient dans l'écran (49 à 341 px pour 390).
- « En bref » (`#quick`) et « Personnage » (`#sheet`) s'ouvrent et se ferment avec Échap. Aucun reste de français en EN.
- Son : « Sound: on » devient « Sound: off » (`aria-pressed` passe à false). Musique : « off » devient « on ». L'état est conservé au rechargement.
- Langue : `#langBtn` change `lang`, `title`, les panneaux, le mode classique et les aria-labels. Aucun anglais résiduel en FR, hors noms propres (« Google Play », « React Native »…).
- Liens : `cv/Haritiana_Ranaivojaona_CV.pdf` et `cv/Haritiana_Ranaivojaona_Resume.pdf` en 200 `application/pdf`. `og.png`, `robots.txt` et `sitemap.xml` en 200. Toutes les ancres (`#classique`, `#s-metiers`, `#s-nona`, `#s-projets`, `#s-parcours`, `#s-contact`) existent. Les liens externes (GitHub, LinkedIn, nona.razone.mg, autohub.mg, Play Store, App Store, 3r-studio.netlify.app) n'ont pas été vérifiés (réseau bloqué).
- Aucune image cassée. Aucune image sans `alt`. Aucun bouton sans nom accessible. Aucun débordement horizontal de page (`scrollWidth` égal à la largeur de la fenêtre dans les 3 tailles). Les débordements relevés sont internes aux carrousels et barres défilantes (voir M3).

## Bruit d'environnement (non imputable au site)
- `https://gc.zgo.at/count.js` : `net::ERR_TUNNEL_CONNECTION_FAILED`, qui produit la seule erreur console (« Failed to load resource »).
- `https://fonts.googleapis.com/css2?...` : `net::ERR_BLOCKED_BY_ORB`. Les polices de secours sont donc utilisées sur toutes les captures.
- Aucun avertissement console. Aucune exception JS (`pageerror`) dans les 4 sessions.

## Captures (`captures/0/`)
| Fichier | Étape |
|---|---|
| desktop-01-intro.png | Intro 1280×720 (EN, langue navigateur) |
| desktop-02-jeu-demarre.png | Jeu lancé |
| desktop-03-marche-saut.png | Marche et saut, bulle de succès (m6) |
| desktop-04-panneau-1.png | Panneau d'accueil |
| desktop-04-panneau-2.png | Sac à dos, boutons CV |
| desktop-04-panneau-3.png | Kiosque Design Adobe, galerie et compétences |
| desktop-05-fin-niveau.png | Écran de fin tronqué (M1, m1) |
| desktop-06-classique-en.png | Mode classique EN, mauvaise pastille active (m4) |
| desktop-06-classique-fr.png | Mode classique après passage en FR |
| desktop-07-intro-fr.png | Intro avec la locale fr-FR |
| desktop-08-en-bref.png | Fenêtre « En bref » |
| desktop-09-son-coupe.png | Son coupé, musique activée |
| mobile-01-intro-portrait.png | Intro 390×844, barre d'outils coupée (M3) |
| mobile-03-pad-marche-portrait.png | Marche au pad, chevauchement bulle et bouton C (m5) |
| mobile-04-panneau-portrait.png | Panneau en portrait |
| mobile-05-classique-en-portrait.png | Mode classique en portrait, nav coupée (M3) |
| mobile-06-intro-paysage.png | Intro 844×390 |
| mobile-07-jeu-paysage.png | Jeu en paysage, pad sur les côtés |
| mobile-08-panneau-paysage.png | Panneau en paysage (m7) |
| mobile-09-classique-paysage.png | Mode classique en paysage |
