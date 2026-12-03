# Test — tour 2 (dernier tour)

Date : 2026-12-03 · Branche `equipe/iteration-1` · commit testé `3a239dd` (avec `1b6ef41`, qui corrige B1 et M4) · Serveur local `python3 -m http.server 8080`
Navigateur : Google Chrome (`/usr/bin/google-chrome`, Playwright, headless). Google Fonts et GoatCounter sont bloqués par l'environnement : ce bruit n'est pas compté.
Captures : `captures/2/`.

Méthode : identique au tour 1. Le script ajoute à la volée, dans la réponse HTTP, une ligne qui expose en lecture l'état du jeu (`window.__T` : héros, objet proche, lieux trouvés, file des bulles `toastQ`, `sessT`, `moved`, lémurien). Le dépôt n'est pas modifié. Le tactile passe par de vrais `Input.dispatchTouchEvent` envoyés par CDP. Le doigt reste posé 40, 120, 400 ou 900 ms.

## Verdict rapide

**Aucun bug bloquant ni majeur.** B1 (panneau qui se referme au toucher) et M4 (4e tuile de l'écran de fin coupée en portrait) sont corrigés. Le parcours complet au clavier passe à 22/22. Les nouveautés du tour 2 fonctionnent : menu Options, « En bref » centré sur le développement, « Succès · x/8 », « Sound ✓ », nav du mode classique, pied de page, bulles calmées. Il reste 3 nouveaux bugs mineurs (m13 à m15) et des mineurs déjà connus. Lighthouse mobile : Performance 97 à 98, Accessibilité 100, Bonnes pratiques 96, SEO 100. L'audit `label-content-name-mismatch` passe désormais.

## Mesures

| Mesure | 1280×720 | 390×844 | 844×390 |
|---|---|---|---|
| First Contentful Paint (local) | 192 ms (220) | 292 ms (192) | 224 ms (236) |
| DOMContentLoaded / load | 170 / 281 ms | 264 / 354 ms | 205 / 303 ms |
| Ressources au démarrage | 74 · 580 Ko, HTML 162 Ko | 74 · 576 Ko | 75 · 581 Ko |
| Images/s en marche (rAF sur 3 s) | 60, pire image 17 ms | 60, pire image 17 ms | 60, pire image 17 ms |
| Images/s sur l'écran de fin | 60, pire image 17 ms | — | — |

Les valeurs entre parenthèses viennent du tour 1. Les écarts de FCP en local (±100 ms) sont du bruit de mesure. Le HTML passe de 159 à 162 Ko. Aucune chute d'images/s visible.

**Lighthouse 13.7 (mobile, local, 3 passages)** : Performance **98 / 97 / 98** · Accessibilité **100** · Bonnes pratiques **96** · SEO **100**.
FCP 1,7 à 1,9 s · LCP 1,7 à 2,2 s · TBT 20 à 160 ms · CLS 0 · poids total 855 Kio.
Audits à surveiller (inchangés) : `unsized-images` (`img/nona-archi.svg`, m12), `forced-reflow-insight`, `unused-javascript`, `lcp-discovery-insight`, `errors-in-console` (GoatCounter, environnement). `label-content-name-mismatch` passe (m10 corrigé).

## Vérifications prioritaires

### 1. B1 au vrai toucher et M4

Scénario : lancer le jeu, marcher jusqu'au panneau d'accueil, toucher E du pad, attendre 1,5 s.

| Durée d'appui sur E | 390×844 | 844×390 |
|---|---|---|
| 40 ms | reste ouvert | reste ouvert |
| 120 ms | reste ouvert | reste ouvert |
| 400 ms | reste ouvert | reste ouvert |
| 900 ms | reste ouvert | reste ouvert |

Trace : `panel hidden=false` → `click:panel`. Le clic synthétique arrive bien sur le fond, mais il est désormais ignoré. Un toucher sur le fond un peu plus tard ferme bien le panneau (8 cas sur 8). Le parcours mobile complet (`mob.py`) ouvre aussi le panneau d'accueil (120 ms) et la boîte aux lettres (400 ms) au vrai toucher, sans contournement. B1 est **corrigé**. Captures : `mobile-04-panneau-portrait.png` et `mobile-08-panneau-paysage.png`, obtenues cette fois au vrai toucher.

M4 est **corrigé** : en 390×844, la grille des chiffres passe sur 2 colonnes (x 44 à 190 et 200 à 346, `<dialog>` de 19 à 371). Les 4 tuiles sont entières en EN comme en FR. L'écran de fin tient en hauteur (72 à 772 sur 844), les 4 boutons sont visibles et le focus est sur « Contact me ». Captures : `mobile-10-fin-portrait.png` et `mobile-10-fin-portrait-fr.png` (« Succès · 0/8 »). Paysage : 4 tuiles sur une ligne, de 22 à 368 sur 390 (`mobile-11-fin-paysage.png`).

### 2. Arrivée au premier panneau, bulles et lémurien

Relevé toutes les 0,5 à 1 s (`arr.py`), dans les 3 tailles :
- Pendant 9 s d'attente sans bouger après « Jouer » : aucune bulle, file vide, lémurien invisible (`vis` 0). La bulle « Prochaine découverte » n'apparaît pas non plus.
- À l'arrivée devant le panneau d'accueil (`near` = 0, 10 s de jeu) : aucune bulle et aucun lémurien pendant 2,8 s. L'étiquette « E READ » est dégagée. Captures : `desktop-arrivee-panneau.png`, `mobile-port-arrivee-panneau.png`, `mobile-land-arrivee-panneau.png`.
- Après lecture et fermeture du panneau, le lémurien apparaît en fondu (`vis` 0,8 puis 1 en 0,5 s). Il n'y a toujours aucune bulle, car rien n'est en file.
- En rejoignant le lémurien, la bulle « A lemur joins you! » s'affiche à un emplacement fixe, centrée sous la HUD (bas de la HUD à 163 px, bulle de 167 à 201 px sur ordinateur ; même règle en portrait et en paysage). Elle ne cache ni le héros ni le panneau. Captures : `desktop-bulle-lemurien.png`, `mobile-port-bulle-lemurien.png`, `mobile-land-bulle-lemurien.png`. Voir m13 pour sa durée.
- Le texte du panneau d'accueil dessiné sur le canvas est en brun foncé avec un contour clair. « Avance pour explorer » a été supprimé. Le texte est lisible sur ordinateur. En portrait, « FULL-STACK · DESIGN · GAME » reste très petit mais visible (`mobile-03-pad-marche-portrait.png`).

### 3. Menu Options

**Ordinateur (1280×720)** :
- Clavier :
  - Tab depuis FR arrive sur « Options ».
  - Entrée ouvre le menu (`aria-expanded` true) et met le focus sur « Sound: on ».
  - ↓ ↓ ↓ parcourt Musique, Plein écran et Personnage ; ↑ remonte.
  - Échap ferme le menu et rend le focus à « Options ».
  - ↓ sur le bouton fermé ouvre le menu.
  - Tab ou Maj+Tab hors du menu le ferme.
- Entrée ou Espace sur un élément bascule le son. Le menu reste ouvert, ce qui permet d'enchaîner les réglages. Le héros ne saute pas et ne bouge pas (y = 300, x = 120 inchangés).
- Souris : un clic ouvre et referme le menu, un clic à l'extérieur (sur le canvas) le ferme.
- « Personnage (C) » ferme le menu et ouvre la fiche. Échap ferme la fiche et le focus revient sur « Options ».
- Le menu fait 200×216 px, sous le bouton, entièrement visible. Capture : `desktop-10-menu-options.png`.

**Paysage (844×390, tactile)** :
- Un toucher ouvre le menu (338 à 538 × 58 à 274 px, entièrement visible). Capture : `mobile-12-menu-options-paysage.png`.
- Toucher « Music » la bascule et le menu reste ouvert.
- Un toucher sur la marge, le canvas, l'en-tête ou un bouton du pad ferme le menu (10 cas sur 10), mais seulement au relâchement. Voir m14.
- « Plein écran » et « Personnage » sont maintenant accessibles en paysage, alors que « Personnage » était masqué au tour 1.

**Portrait (390×844)** : inchangé. « Options » est masqué (`display:none`). FR, « Sound ✓ » et « Music ✕ » restent dans la barre, puis Mon CV, En bref et Mode classique en 3 colonnes. Rien n'est coupé, en FR comme en EN. Plein écran et Personnage restent masqués dans la barre ; le bouton C reste dans la scène.

### 4. Contenu et interface

- **« En bref »** (FR et EN, captures `desktop-08-en-bref.png` en FR et `desktop-08-en-bref-autre-langue.png` en EN) :
  - Ligne de poste : « Développeur full-stack (React Native · NestJS) · remote ou relocalisation » / « Full-stack developer (React Native · NestJS) · remote or relocation ».
  - Le pitch part de RAZONE depuis 2025 et de Nona.
  - Première carte « RECHERCHE / LOOKING FOR » : « CDI en remote (UTC+3) ou avec relocalisation » / « Full-time role, remote (UTC+3) or with relocation ».
  - **Plus aucune mention de « 5 ans de design » dans « En bref »**. Elle reste volontairement dans le panneau d'accueil et dans le kiosque Design.
- **Panneau d'accueil** : titre « Haritiana, full-stack developer & designer » / « Haritiana, développeur full-stack et designer ».
- **Écran de fin** : « Achievements · 3/8 » / « Succès · 0/8 ». m9 corrigé.
- **Bouton son en portrait** : « Sound ✓ » / « Son ✓ » (nom accessible « Sound: on » / « Son : oui »). L'audit Lighthouse passe. m10 corrigé.
- **Nav du mode classique (ordinateur)** :
  - « ▶ Play » en vert menthe, bordure en tirets, `href="#wrapgame"`.
  - Section active (« Nona ») : bordure menthe et soulignement intérieur de 3 px.
  - « My resume » : fond doré plein, texte sombre, poussé à droite.
  - On ne peut plus confondre le CV avec la pastille active. La pastille active suit bien les clics : Projects, Crafts, Journey et Contact.
  - En FR : « ▶ Rejouer | Nona | Projets | Métiers | Parcours | Contact | Mon CV ».
  - Capture : `desktop-06-classique-en.png`.
- **Lien « ▶ Rejouer »** : il ramène le jeu en haut de l'écran (`desktop-11-rejouer.png`). Voir m15.
- **Pied de page** : « Haritiana · portfolio jouable. Monde et moteur codés à la main en JavaScript, sans librairie. Sprites du personnage, des bugs et des commits générés avec SpriteCook. » (FR et EN). `.hint` n'existe plus sous le jeu.
- **Intro** : les choix secondaires n'ont plus de sous-titre (« Version 30 s », « Mode classique »). « Jouer » garde « 2 min · clavier ou tactile » sur ordinateur. Le bouton « Passer en paysage » est en contour doré (`mobile-01-intro-portrait.png`).
- **Style** : `.stbtn` a des coins de 4 px et une ombre dure de 3 px ; les cases de la HUD ont des coins de 3 px.

### 5. Régressions

- **Parcours complet au clavier** (1280×720) :
  - 24 objets ouverts (22 lieux, plus le sac et l'appareil photo), 0 échec, 22/22, en 1 min 04.
  - `inert` est relâché après chaque panneau.
  - Galerie : 10 images, flèche droite, Échap. `main` est inert pendant la visionneuse, et le panneau reste ouvert après Échap.
- **Écran de fin** :
  - Ordinateur : de 88 à 633 px sur 720, `scrollTop` 0, focus sur « Contact me ».
  - Échap le ferme et rend le focus au canvas, le jeu reprend.
  - Le clic extérieur et « Keep exploring » le ferment.
  - « Start over » remet à 0/22 et x = 120 ; le héros avance ensuite de 96 px en 0,5 s.
  - Au toucher, l'extérieur et « Recommencer » marchent en portrait comme en paysage.
- **Sauvegarde** : après rechargement, « Continue · 22/22 » et x = 7164 ; l'écran de fin ne se rouvre pas. Une sauvegarde à 21/22 est bien reprise en portrait comme en paysage. Le son, la musique et la langue sont conservés.
- **Langue** : `lang` passe à `fr`, avec le titre, l'intro, la ligne de poste, `#loadtxt`, le lien d'évitement et le `h1`. Recherche de mots de l'autre langue : en EN, seul « Docker » ressort ; en FR, seuls des termes techniques (« superadmin », « Google Play », « React Native »).
- **Son et musique** (via le menu Options) : `aria-pressed` correct, sauvegardés (`haritiana-mute` = 1, `haritiana-music` = 1) et conservés après rechargement. Capture : `desktop-09-son-coupe.png`.
- **Mode classique** : l'ordre Nona > Projets > Métiers > Parcours > Infos pratiques > Contact est inchangé. Le pad reste hors écran en paysage (bas à −10 px).
- **PDF** : `cv/Haritiana_Ranaivojaona_CV.pdf` (200, application/pdf, 78 Ko) et `cv/Haritiana_Ranaivojaona_Resume.pdf` (200, application/pdf, 77 Ko).
- **Liens et images** :
  - 52 liens locaux vérifiés, 0 cassé ; toutes les ancres existent ; 0 image cassée.
  - Débordement horizontal : 0 dans les 3 tailles.
- **Console** : 0 exception JS, 0 avertissement, 0 réponse 4xx ou 5xx locale dans toutes les sessions.

## Bugs

### Bloquant
Aucun.

### Majeur
Aucun.

### Mineur

**m13. La bulle « Un lémurien te rejoint ! » ne reste affichée qu'environ 0,8 s.** (nouveau)
- Reproduction : lancer le jeu, lire le panneau d'accueil, avancer jusqu'au lémurien (x ≈ 530).
- Constat : la bulle s'affiche, puis `award('friend')` appelle `toast()` 700 ms plus tard. Rien n'étant en attente à ce moment, la bulle de succès remplace aussitôt la précédente, au lieu d'attendre ses 2,6 s. Mesure : « A lemur joins you! » à t = 18,1 s, « Achievement unlocked: Lemur friend » à t = 19,0 s. Même comportement dans les 3 tailles.
- Capture : `desktop-bulle-lemurien.png` (bulle en début de fondu).

**m14. Paysage : le menu Options reste ouvert pendant qu'on joue au pad et cache le héros.** (nouveau)
- Reproduction : 844×390 tactile. En jeu, toucher « Options », puis maintenir ▶ sur le pad.
- Constat : le menu (200×216 px, centré en haut de la scène) reste affiché tant que le doigt est posé, et le héros passe dessous. Il se ferme au relâchement, grâce au `click` synthétique (10 cas sur 10 pour ◀, ▶, E et Saut, à 100 et 600 ms). Le jeu n'est pas en pause pendant ce temps.
- Capture : `mobile-13-menu-ouvert-en-jeu-paysage.png`.

**m15. Le lien « ▶ Rejouer » laisse le focus sur la page.** (nouveau, très mineur)
- Reproduction : ordinateur, mode classique, cliquer « ▶ Play ».
- Constat : la page défile jusqu'à `#wrapgame` (bord haut de la scène à 0, en-tête hors écran), mais le focus reste sur `BODY`. Au clavier, il faut retabuler pour atteindre « Jouer ». Le lien ne relance pas la partie ; c'est sans doute voulu.
- Capture : `desktop-11-rejouer.png`.

**m11 (suite). Nav du mode classique en portrait : 3 pastilles sur 7 hors écran au départ.**
- La confusion de couleurs est réglée : CV doré plein, active soulignée en menthe.
- Avec « ▶ Play » en plus, l'ordre en portrait devient : My resume, ▶ Play, Nona, Projects, Crafts (coupée à 364–437 px), Journey, Contact. Défilement horizontal de 655 px pour 390, avec un fondu à droite.
- Capture : `mobile-05-classique-en-portrait.png`.

**m6 (suite). La bulle du villageois passe encore sous le héros.** Les bulles de succès et du lémurien sont réglées. En revanche, la bulle dessinée sur le canvas par le villageois (« Salama! We… to th ») est masquée par le sprite du héros quand celui-ci passe devant en sautant. Capture : `desktop-03-marche-saut.png`.

**m12, m3, m8** : inchangés (SVG sans dimensions, meta description non traduite, langue selon le navigateur).

## Suivi

| Bug | État au tour 2 |
|---|---|
| B1 E du pad referme le panneau | **Corrigé** (portrait et paysage, 40 à 900 ms) |
| M4 4e tuile de l'écran de fin en portrait | **Corrigé** |
| m6 Bulles sur le panneau d'accueil | **Corrigé** pour les bulles de jeu ; la bulle du villageois passe encore sous le héros |
| m9 « 3 succès sur 8 » | **Corrigé** (« Succès · 3/8 ») |
| m10 « SFX ✓ » sans rapport avec le nom accessible | **Corrigé** (« Sound ✓ », audit OK) |
| m11 Nav du mode classique | **Partiel** : couleurs réglées, débordement en portrait toujours là |
| m12 SVG sans dimensions | Inchangé |
| m3, m8 | Inchangés |

## Bruit d'environnement (non imputable au site)
- `https://gc.zgo.at/count.js` renvoie `net::ERR_TUNNEL_CONNECTION_FAILED` : ce sont les seules erreurs console.
- `https://fonts.googleapis.com/css2?...` renvoie `net::ERR_BLOCKED_BY_ORB`, d'où les polices de secours sur les captures.
- Liens externes (GitHub, LinkedIn, nona.razone.mg, autohub.mg, Play Store, App Store, 3r-studio.netlify.app) : non vérifiés, le réseau est bloqué.

## Captures (`captures/2/`)
| Fichier | Étape |
|---|---|
| desktop-01-intro.png | Intro 1280×720 EN, bouton Options |
| desktop-03-marche-saut.png | Marche et saut, bulle du villageois (m6 suite) |
| desktop-04-panneau-1.png | Panneau d'accueil, nouveau titre |
| desktop-04-panneau-3.png | Kiosque Design, galerie |
| desktop-05-fin-niveau.png | Écran de fin, « Achievements · 3/8 » |
| desktop-06-classique-en.png | Nav du mode classique : Play, active soulignée, CV doré plein |
| desktop-06-classique-fr.png | Mode classique en FR |
| desktop-07-intro-fr.png | Intro avec la locale fr-FR |
| desktop-08-en-bref.png | « En bref » en FR : ligne de poste, carte Recherche |
| desktop-08-en-bref-autre-langue.png | « At a glance » en EN : carte Looking for |
| desktop-09-son-coupe.png | Son coupé, musique activée via Options |
| desktop-10-menu-options.png | Menu Options ouvert au clavier |
| desktop-11-rejouer.png | Après le lien « ▶ Play » du mode classique (m15) |
| desktop-arrivee-panneau.png | Arrivée au premier panneau : « E READ » dégagé |
| desktop-bulle-lemurien.png | Bulle du lémurien sous la HUD (m13) |
| mobile-01-intro-portrait.png | Intro 390×844, « Sound ✓ », bouton paysage en contour |
| mobile-03-pad-marche-portrait.png | Marche au pad, aucune bulle |
| mobile-04-panneau-portrait.png | Panneau ouvert au vrai toucher (120 ms) |
| mobile-05-classique-en-portrait.png | Nav du mode classique en portrait (m11 suite) |
| mobile-06-intro-paysage.png | Intro 844×390 |
| mobile-07-jeu-paysage.png | Jeu en paysage, pad |
| mobile-08-panneau-paysage.png | Panneau ouvert au vrai toucher (120 ms) |
| mobile-09-classique-paysage.png | Mode classique en paysage |
| mobile-10-fin-portrait.png | Écran de fin en portrait, 4 tuiles entières (M4 corrigé) |
| mobile-10-fin-portrait-fr.png | Écran de fin en portrait FR, « Succès · 0/8 » |
| mobile-11-fin-paysage.png | Écran de fin en paysage |
| mobile-12-menu-options-paysage.png | Menu Options en paysage |
| mobile-13-menu-ouvert-en-jeu-paysage.png | Menu ouvert pendant l'appui sur le pad (m14) |
| mobile-port-arrivee-panneau.png | Arrivée au premier panneau, portrait |
| mobile-land-arrivee-panneau.png | Arrivée au premier panneau, paysage |
| mobile-port-bulle-lemurien.png | Bulle du lémurien, portrait |
| mobile-land-bulle-lemurien.png | Bulle du lémurien, paysage |

Scripts de test : `/tmp/t2/` (common.py, desk.py, desk2.py, mob.py, act4.py, arr.py, opt.py, opt2.py, opt3.py, fr.py, fps.py). Le serveur 8080 est arrêté.
