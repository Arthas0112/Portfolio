# Revue UX/UI — tour 0 (état initial)

Sources : `test-0.md`, `captures/0/` (20 captures relues), `index.html` (CSS l. 22-293, HTML l. 295-381, JS : clavier, pad, panneaux, son).

## Verdict : REFUSÉ

Le premier écran est bon sur ordinateur : on sait en 3 s qui est Haritiana, quoi faire et comment jouer. On voit aussi comment lire le CV sans jouer (bouton CV en haut, « Version 30 s », « Mode classique »). Le refus vient du mobile et de l'accessibilité :
- la barre d'outils est tronquée en portrait ;
- le pad tactile recouvre le mode classique en paysage ;
- l'écran de fin est coupé ;
- il manque `h1` et `main` ;
- les modales n'ont pas de piège à focus ;
- un texte n'atteint pas le contraste minimal ;
- plusieurs cibles tactiles font moins de 44 px.

## Grille de contrôle

| Point | État | Remarque |
|---|---|---|
| Qui / quoi / comment jouer | OK | Titre, rôle et touches lisibles. En tactile, les touches sont masquées mais le pad reste visible. |
| CV sans jouer | Partiel | OK sur ordinateur et en paysage. En portrait, « En bref » et « Mode classique » sont hors écran (M3). En EN, l'étiquette « Resume » est ambiguë (U6). |
| Clavier | OK | Flèches, ZQSD/WASD, Espace, E/Entrée, C, Échap |
| Tactile | Partiel | Pad de 64 px, mais aucun retour visuel à l'appui (U4). Le pad reste affiché sur le mode classique en paysage (U1). |
| Manette | Absent | `getGamepads` n'est jamais appelé (U10) |
| Cibles ≥ 44 px | KO | Bouton C 36 px, barre d'outils en paysage 34 px, « Quitter le paysage » 34 px, onglets de la fiche 36 px, « Recommencer » 40 px, ✕ plein écran 42 px |
| Panneaux : Échap / clic extérieur | Partiel | Échap marche partout. Le clic extérieur ne ferme pas `#end`. |
| Focus visible | Partiel | L'anneau doré est visible. Les panneaux `#panel` et `#end` n'ont pas de piège à focus (Tab sort vers la barre d'outils) et `hideEnd()` ne rend pas le focus (U5). |
| Classique + bilingue | OK | Accessible en un clic. Contenu équivalent, sauf `#loadtxt` et les meta (m2, m3 du test). |
| Contraste ≥ 4,5:1 | KO | Succès verrouillés à 2,66:1 (U7). Le reste passe : `--muted` sur `--panel` 8,4:1, or sur panel 10,7:1, texte sur menthe 11,7:1. |
| Textes alternatifs | OK | Galeries, visionneuse et canvas (`aria-label`). Le portrait de la fiche a `alt=""`, ce qui est correct pour une image décorative. |
| prefers-reduced-motion | OK avec réserve | CSS et moteur (caméra, météo, cycle du ciel, rebond) respectent la préférence. En revanche, la page saute vers `#classique` au chargement (U11). |
| Son | OK | Bouton visible dans les 3 formats. La musique est coupée par défaut, l'état est mémorisé. Les bruitages sont actifs par défaut mais ne jouent qu'après un geste : acceptable. |

---

## Problèmes classés

### Majeurs

**M3. Barre d'outils tronquée en portrait (390×844)** — agent : **web-dev**
Constat : en portrait, `.tools` défile horizontalement sans que rien ne le signale. Seuls « Resume », « FR » et « Sound » sont visibles : un recruteur sur téléphone ne voit ni « En bref » ni « Mode classique ». Dans le mode classique, la nav `.cnav` cache aussi le bouton CV et « Contact ».
Correction :
1. HTML : couper `.tools` en deux groupes, sans changer l'ordre sur ordinateur.
   ```html
   <div class="tools">
     <div class="tg aux">#langBtn #snd #mus #fsBtn #charTop</div>
     <div class="tg main">#quickTop #cvTop <a href="#classique"></a></div>
   </div>
   ```
   CSS : `.tools .tg{display:flex;gap:8px}`
2. CSS dans `@media (max-width:560px)` : supprimer le défilement et le masque, puis passer en grille sur 2 lignes.
   ```css
   .top{display:grid;grid-template-columns:auto 1fr;gap:8px 10px;flex-wrap:initial}
   .tools{display:contents;overflow:visible;-webkit-mask-image:none}
   .tools .aux{justify-content:flex-end;gap:6px}
   .tools .main{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
   .tools .main .btn{padding:0 8px;font-size:13px}
   #charTop,#fsBtn{display:none}
   ```
   `#charTop` et `#fsBtn` font doublon avec le bouton C de la scène et « Passer en mode paysage ». Retirer aussi la règle `#cvTop{order:-1}`.
3. Libellés courts en portrait pour que la ligne 1 tienne dans 358 px :
   - dans `sndUI()` et `musUI()`, si `matchMedia('(max-width:560px)').matches`, afficher « Son ✓ / Son ✕ » et « Musique ✓ / Musique ✕ » (EN : « SFX ✓ », « Music ✓ ») ;
   - garder `aria-pressed` ;
   - écouter `change` sur la media query.
4. Nav `.cnav` en portrait : `@media (max-width:560px){.cnav a.cv{order:-1;margin-left:0}.cnav{-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent);scroll-snap-type:x proximity}.cnav a{scroll-snap-align:start}}`. Dans l'observer qui gère `.on`, appeler `a.scrollIntoView({inline:'nearest',block:'nearest'})` sur la pastille active.
Vérifier : 390×844 sans aucun défilement horizontal dans `.top` ; « En bref », « CV » et « Mode classique » visibles sans geste.

**U1. Le pad tactile reste affiché par-dessus le mode classique en paysage** — agent : **web-dev** (nouveau, absent du test)
Constat : `mobile-09-classique-paysage.png`. Les boutons ◀ ▶ masquent le titre « The portfolio, classic view », et E et Saut flottent à droite. En cause, `.pad{position:fixed}` dans `@media (pointer:coarse) and (orientation:landscape) and (max-height:540px)` (l. 288) : le pad suit le défilement sur toute la page.
Correction : ancrer le pad à la zone de jeu plutôt qu'à l'écran.
```css
.wrapgame{position:relative}
@media (pointer:coarse) and (orientation:landscape) and (max-height:540px){ .pad{position:absolute;bottom:10px} }
```
Garder le reste de la règle. Ne pas toucher à `body.force-land .pad`, qui est déjà en `absolute`.
Vérifier : 844×390, défiler jusqu'à `#classique` : aucun bouton du pad n'est visible.

**M1. Écran de fin tronqué, ouvert défilé vers le bas** — agent : **web-dev**
Cause réelle :
- `.stage{container-type:size}` (l. 201) impose une containment de taille et de mise en page ;
- l'élément devient donc le bloc conteneur des descendants en `position:fixed`, et le `position:fixed` de `#panel` et `#end` (l. 291) reste borné à la scène ;
- sur ordinateur, la carte tient dans la scène mais son contenu déborde ;
- `endClose.focus()` fait alors défiler la carte jusqu'en bas : badge et « Game complete » sont coupés (`desktop-05-fin-niveau.png`).
Correction :
1. Faire de `#end` un `<dialog class="quick endd" id="end">` placé hors de `.stage`, à côté de `#quick`. Il s'ouvre avec `showModal()` : il passe ainsi dans la couche supérieure, avec Échap, inertie du fond et piège à focus natifs. Le fermer avec `close()`. Ajouter `end.addEventListener('click',e=>{if(e.target===end)hideEnd()})`.
2. Rendre l'écran plus compact pour qu'il tienne sans défilement en 1280×720 :
   ```css
   .endd .badge{width:64px;height:64px;margin-bottom:6px}
   .endd .badge span{font-size:16px}
   .endd .nums{grid-template-columns:repeat(4,1fr)}
   .endd .ach span{display:none}
   ```
   Le dernier sélecteur masque la description des succès (envelopper ce texte dans un `<span>` dans `achHTML`) ; le titre suffit, et la description reste dans `title`.
   ```css
   @media (max-height:500px){ .endd .achs{display:none} }
   ```
   En paysage, on remplace la grille par une ligne `#achHead` seule.
3. `document.getElementById('endClose').focus({preventScroll:true})`, puis `end.querySelector('.qin').scrollTop=0`.
4. Mettre « Me contacter » et « CV » en tête, puis « Continuer à explorer » et « Recommencer » en `.btn` discrets.
Vérifier : 1280×720 et 844×390, badge 100 % visible à l'ouverture, aucune barre de défilement en 1280×720.

**M2. Ni `<h1>` ni `<main>`** — agent : **web-dev** (relecture SEO : **perf-seo**)
Correction :
- `<div class="top">` devient `<header class="top">`.
- Le `<span class="brand">` devient :
  ```html
  <h1 class="brand"><span data-t="brand">HARITIANA</span><span class="sr" data-t="h1Sub">, développeur full-stack et designer</span></h1>
  ```
  CSS : `h1.brand{margin:0;font-weight:400;font-size:15px}`. EN : « , full-stack developer and designer ».
- Ajouter `.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}`.
- Envelopper `#wrapgame` et `#classique` (pas le `footer`) dans `<main id="main">…</main>`. Ajouter `<body>` explicitement.
- Lien d'évitement, premier élément du body :
  ```html
  <a class="skip btn primary" href="#classique" data-t="skip">Aller au contenu sans jouer</a>
  ```
  CSS : `.skip{position:absolute;left:8px;top:-60px;z-index:100}.skip:focus{top:8px}`.

### Moyens

**U4. Aucun retour visuel à l'appui sur le pad** — agent : **web-dev**
Constat : `.pad button` n'a ni état `:active` ni classe d'appui. Avec `touch-action:none` et la capture du pointeur, `:active` est peu fiable sur iOS.
Correction :
- JS : dans le gestionnaire `on` du pad, ajouter `b.classList.add('dn')` ; dans `off`, `b.classList.remove('dn')`.
- CSS : `.pad button.dn{transform:translateY(2px);filter:brightness(1.25);box-shadow:inset 0 0 0 2px var(--fg)}`.
- Ajouter `.pad button{transition:transform 60ms}` en dehors de reduced-motion.

**U5. Modales : focus non piégé, non restitué, clic extérieur incomplet** — agent : **web-dev**
Constat : `#panel` (`role="dialog" aria-modal="true"`) laisse Tab sortir vers la barre d'outils et la page. `hideEnd()` ne rend pas le focus. Le clic extérieur ne ferme pas `#end`.
Correction :
- `#end` : réglé par la conversion en `<dialog>` (M1).
- `#panel` : à l'ouverture, `document.querySelectorAll('.top,.pad,#classique,footer,.stage>:not(#panel)').forEach(n=>n.inert=true)` ; à la fermeture, retirer `inert`.
- Si `.stage>:not(#panel)` pose problème, appliquer `inert` au canvas, au HUD, à la carte et à `.stbtn`.
- Bouton « Fermer » du panneau : sur écran tactile, le texte gris seul ne se repère pas. Ajouter `.x{border:1.5px solid var(--line);border-radius:10px;padding:0 12px;margin:-8px -10px 0 8px}`, et le libellé « ✕ Fermer » via `T.close`.

**U6. « Resume » est ambigu en anglais dans un jeu** — agent : **copywriter-recruteur**, puis **web-dev**
Constat : dans un jeu, « Resume » se lit « reprendre la partie », surtout sur l'écran de fin (« Contact me · Resume · Keep exploring »), au moment même où on veut le CV.
Correction : `T.en.cv:'My resume'`. Sur l'écran de fin et dans le sac : `'Resume (PDF)'`. Côté FR, « Mon CV » reste.

**U7. Contraste des succès verrouillés : 2,66:1** — agent : **web-dev**
Constat : `.ach{opacity:.45}` estompe aussi le fond ; le titre ne monte qu'à 3,76:1 (`desktop-05`).
Correction : `.ach{opacity:1;color:#9A95AF;background:transparent;border:1.5px dashed var(--line)}`. Cela donne 5,8:1 sur panel et 5,3:1 sur panel2. Ajouter `.ach:not(.on) b{color:#9A95AF}`, et `.ach:not(.on) b::before{content:"◇ "}` (ou une icône pixel de cadenas) pour signaler « verrouillé » autrement que par la couleur.

**U8. Cibles tactiles < 44 px** — agent : **web-dev**
- `.stbtn` (bouton C), `@container (max-width:620px)` : remplacer `min-width:36px;min-height:36px` par 44px et `top:36px` par `top:34px`. Ce bouton chevauche aussi la bulle (m5) : voir U9.
- Barre d'outils en paysage tactile (l. 288) : `.top .btn{min-height:34px}` devient `min-height:44px`. Si la hauteur manque, masquer `#charTop` et `#fsBtn` comme en portrait (doublons) ; on gagne ainsi la place sans réduire les cibles.
- `.landexit{min-height:44px;font-size:12px}`, `.sheet .tabs button{min-height:44px}`, `.restartbtn{min-height:44px}`, `.mexit{width:44px;height:44px}`.
- Mini-carte `.map .zbtn` (22 px) : tolérée, car c'est un raccourci et un autre chemin existe. Mettre quand même `@media (pointer:coarse){.map{height:32px}.map .zbtn{height:32px}}`.

**U9. Bulles de succès qui masquent le panneau d'accueil et le bouton C (m5, m6)** — agent : **game-designer**
Correction :
- ne débloquer aucun succès avant 6 s de jeu, ou attendre que le héros ait dépassé le panneau d'accueil (mettre « Ami des lémuriens » en file) ;
- faire apparaître le héros à gauche du panneau, sans le chevaucher, pour que « AVANCE POUR EXPLORER > » reste lisible ;
- côté web-dev : `.toast.bub` ne doit jamais monter au-dessus de `top:84px` dans un conteneur de moins de 620 px (borner la position calculée en JS).

### Mineurs

**U10. Pas de support manette** — agent : **web-dev** (réglage : **game-designer**)
Ajouter une lecture de `navigator.getGamepads()` dans `frame()` quand l'événement `gamepadconnected` a été reçu :
- stick ou croix gauche/droite vers `keys.left/right` ;
- A (bouton 0) : saut ;
- X ou B (2 / 1) : `act` ;
- Start (9) : `play` ou fermer un panneau.
Afficher dans `toast` : « Manette détectée ». Faible priorité pour des recruteurs, mais demandé dans la grille.

**U11. Avec reduced-motion, la page saute vers le mode classique** — agent : **web-dev**
`if(reduce&&!location.hash){…scrollIntoView()}` cache le premier écran et l'intro. Le choix « Mode classique » existe déjà dans l'intro. Supprimer ce saut, ou le remplacer par la mise en avant visuelle du bouton « Mode classique » (`.choice` en premier).

**U12. « Passer en mode paysage » rivalise avec « Jouer » en portrait** — agent : **web-dev**
`#landBtn` porte `btn primary`, en menthe pleine largeur, juste sous le pad (`mobile-01`). Retirer `primary` et ajouter `.landbtn{border-style:dashed;color:var(--gold)}` : l'œil doit aller à « Jouer ».

**U13. Mauvaise pastille active dans `.cnav` (m4)** — agent : **web-dev**
Dans l'observer de la nav, `rootMargin:'-20% 0px -70% 0px'` rate le premier `h3` à l'arrivée sur `#classique`. Activer par défaut `a[href="#s-metiers"]` quand `#classique` entre dans la vue, et ajouter `aria-current="true"` sur la pastille `.on`.

**U14. « Lire plus » affiché sans troncature (m7)** — agent : **web-dev**
Après `clampPanel`, faire `requestAnimationFrame`. Si aucun `.pcl` n'a `scrollHeight>clientHeight+1` et qu'il n'y a pas de `.phid`, retirer `.rdm`.

**U15. Restes en français en EN (m2, m3)** — agent : **web-dev**
- Mettre à jour `#loadtxt` dans `applyLang()`.
- Changer `meta[name=description]` au changement de langue.

**U16. Pas de retour du mode classique vers le jeu** — agent : **web-dev**
Dans le mode classique, la barre du haut n'est plus visible. Ajouter dans `.cnav`, en premier, `<a href="#wrapgame" data-t="navPlay">▲ Jouer</a>`, ainsi qu'un lien identique dans le footer.

## Ce qui est bien et à garder
- Intro en 3 choix (Jouer · Version 30 s · Mode classique) : excellente pour un recruteur pressé.
- Bouton CV doré toujours visible en haut, et CV dans la langue courante (`cvHref()`).
- Focus doré net et ouverture des panneaux avec focus sur « Fermer ».
- Échap partout. « En bref » et la fiche en `<dialog>` natif.
- Respect de reduced-motion jusque dans le moteur. Musique coupée par défaut et état du son mémorisé.

## Résumé (10 lignes)
1. Verdict : **REFUSÉ** (4 majeurs, 6 moyens).
2. M3 (web-dev) : barre d'outils et `.cnav` tronquées en portrait. Passer sur 2 lignes en grille, sans doublons ni défilement.
3. U1 (web-dev, nouveau) : le pad `position:fixed` recouvre le mode classique en paysage. Le passer en `absolute` dans `.wrapgame`.
4. M1 (web-dev) : la cause est `container-type:size` sur `.stage`. Passer `#end` en `<dialog showModal>`, le compacter et faire `focus({preventScroll:true})`.
5. M2 (web-dev, avec perf-seo) : `header`, `h1.brand` avec sous-titre masqué, `main`, lien d'évitement.
6. U4, U5 (web-dev) : état appuyé sur le pad ; `inert` et restitution du focus pour `#panel` et `#end`.
7. U6 (copywriter-recruteur) : « Resume » devient « My resume / Resume (PDF) ».
8. U7, U8 (web-dev) : succès verrouillés à 2,66:1, passer à `#9A95AF` ; toutes les cibles à au moins 44 px.
9. U9 (game-designer) : bulles et héros qui masquent le panneau d'accueil et le bouton C.
10. Mineurs : manette, saut reduced-motion, bouton paysage trop fort, pastille active, « Lire plus », restes FR, retour au jeu.
