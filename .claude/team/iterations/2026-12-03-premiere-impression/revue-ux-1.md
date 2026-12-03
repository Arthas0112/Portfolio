# Revue UX/UI — tour 1

Sources : `test-1.md` (dont « Correctifs après test-1 »), `captures/1/` (20 captures relues), `index.html` au commit `1b6ef41`, et une contre-vérification Playwright de ma part (Chrome, vrais événements tactiles par CDP, doigt posé 150 ms) pour B1 et M4, qui n'avaient pas de capture après correctif.

## Verdict : REFUSÉ (de peu)

Les 4 majeurs du tour 0 (M1, M2, M3, U1) sont corrigés, ainsi que B1 et M4. Sur les 6 moyens, 5 sont réglés. Le refus tient à deux points, tous deux rapides à corriger :
- U9 n'a pas été traité. Au premier panneau, la bulle de succès cache l'invite « E READ », et le héros masque le texte du panneau d'accueil. C'est exactement l'objet de cette itération : la première impression.
- m10 (nouveau, signalé par le test) : en anglais portrait, le nom accessible du bouton son ne contient pas son texte visible. C'est un échec WCAG 2.5.3, niveau A.

## Contre-vérification des correctifs après test-1

| Point | Résultat | Mesure |
|---|---|---|
| B1 : E au tactile | **Corrigé** | 390×844 et 844×390 : marche au pad jusqu'au panneau, appui de 150 ms sur E. Le panneau s'ouvre une fois et reste ouvert (`hidden=false`). La règle « appui commencé sur le fond, plus de 400 ms après l'ouverture » est saine : le clic fantôme est ignoré, et le clic souris à l'extérieur ferme toujours. |
| M4 : 4e tuile de fin en portrait | **Corrigé** | Dialogue de 19 à 371 px. Tuiles en 2×2 : 44-190 et 200-346 px, toutes dedans. Paysage inchangé (4 colonnes, 133 à 711 px dans 112-732 px). La règle 2 colonnes (l. 314) vient bien après la règle 4 colonnes (l. 310). |

## Suivi de la revue du tour 0

| Tour 0 | État | Preuve |
|---|---|---|
| M3 Barre d'outils en portrait | **Corrigé** : 2 lignes, « Mon CV », « En bref » et « Mode classique » visibles sans geste, en 44 px | `mobile-01-intro-portrait.png` |
| U1 Pad sur le mode classique en paysage | **Corrigé** : `position:absolute`, rien ne recouvre plus le mode classique | `mobile-09-classique-paysage.png` |
| M1 Écran de fin | **Corrigé** : `<dialog>` modal, badge visible, focus sans défilement, Échap et clic extérieur ferment, focus rendu ; 4 tuiles visibles dans les 3 formats | `desktop-05`, `mobile-11`, ma capture portrait |
| M2 `h1` / `main` / lien d'évitement | **Corrigé** | `test-1` §5, Lighthouse Accessibilité 100 |
| U4 Retour visuel du pad | **Corrigé** : classe `dn`, décalage de 2 px, bord clair | `mobile-03`, `mobile-07` |
| U5 Modales | **Corrigé** : `inert` sur tout le fond pendant les 24 panneaux, focus rendu, « Close » encadré en 44 px | `mobile-04`, `mobile-08` |
| U6 « Resume » ambigu | **Corrigé** : « My resume », « Resume (PDF) », « Resume (PDF, EN) » | `desktop-05`, `mobile-04` |
| U7 Contraste des succès verrouillés | **Corrigé** : `#9A95AF` sans opacité, bord pointillé, préfixe « ◇ » (couleur non seule porteuse d'information) | `desktop-05` |
| U8 Cibles < 44 px | **Corrigé** : `.stbtn`, barre en paysage, `.landexit`, onglets, `.restartbtn` et `.mexit` à 44 px ; `.zbtn` à 32 px au tactile (raccourci toléré) | CSS l. 202-229, 278 |
| U9 Bulles sur le panneau d'accueil | **Non traité**. Seul progrès : le héros apparaît à gauche du panneau. Voir U9 ci-dessous. | `desktop-03`, `mobile-03`, `mobile-07` |
| U10 Manette | Non traité (mineur) | aucun `getGamepads` |
| U11 Saut vers le classique avec reduced-motion | **Corrigé** | plus de `scrollIntoView` au chargement |
| U12 « Passer en mode paysage » trop fort | Non traité (mineur) : toujours `btn primary` en menthe pleine largeur | `mobile-01`, l. 369 |
| U13 Pastille active | **Corrigé**, avec `aria-current` | l. 919 |
| U14 « Lire plus » | Faux positif du tour 0, clos | `test-1` |
| U15 Restes de FR en EN | **Corrigé** : `#loadtxt` et `meta description` suivent la langue | l. 793 |
| U16 Retour du mode classique vers le jeu | Non traité (mineur) | pas de lien vers `#wrapgame` |

## Grille de contrôle (tour 1)

| Point | État |
|---|---|
| Qui / quoi / comment jouer | OK. L'intro donne maintenant le poste visé et « remote (UTC+3) ou relocalisation ». |
| CV sans jouer | OK dans les 3 formats : « Mon CV », « En bref » et « Mode classique » sont visibles en un coup d'œil. |
| Clavier | OK, parcours 22/22. |
| Tactile | OK après B1, état appuyé visible. |
| Manette | Absent (mineur). |
| Cibles ≥ 44 px | OK. |
| Panneaux : Échap / clic extérieur / focus | OK partout (`#panel`, `#end`, « En bref », fiche, visionneuse). |
| Classique + bilingue | OK. Contenu équivalent, ligne de poste dans les deux langues. |
| Contraste ≥ 4,5:1 | OK. |
| Textes alternatifs | OK. |
| prefers-reduced-motion | OK. |
| Son | OK : musique coupée par défaut, bouton visible. Nom accessible à revoir en EN portrait (m10). |

---

## Problèmes restants, classés

### Moyens (bloquent la validation)

**U9. Au premier panneau, les bulles cachent l'invite « E READ » et le texte d'accueil** — agents : **game-designer** (placement), puis **web-dev**
Constat : à l'arrivée devant le panneau d'accueil, deux bulles s'enchaînent. « A lemur joins you! » s'affiche (lémurien à x = 230, déclenché à moins de 70 px), puis 700 ms plus tard « Achievement unlocked: Lemur friend ». Cette bulle se place juste au-dessus du héros, donc pile sur l'étiquette « E READ » et sur le haut du panneau. Le héros, lui, couvre « FULL-STACK · DESIGN ». C'est visible dans `mobile-03`, `mobile-07`, `desktop-03`, et dans ma capture portrait au moment exact où le joueur doit appuyer sur E.
Correction :
1. game-designer : déplacer le lémurien après le panneau d'accueil (au moins 160 px à droite de celui-ci), pour que sa rencontre suive la première lecture au lieu de la recouvrir.
2. web-dev : ne jamais afficher une bulle pendant qu'un objet est à portée et pas encore lu. Dans `toast(m)`, si `near && !found.has(near.id)`, mettre `m` en file. Vider la file quand `near` repasse à `null` ou à la fermeture du panneau (`closePanel`).
3. web-dev, filet de sécurité dans `placeToast()` : si la boîte calculée chevauche l'étiquette « E … » de l'objet proche, placer la bulle sous la ligne du HUD, centrée (`y = 46` px dans la scène, `x = (sw - bw) / 2`).
Vérifier en 1280×720, 390×844 et 844×390 : de l'apparition du héros à l'ouverture du panneau d'accueil, « E READ » et le texte du panneau restent lisibles.

**m10. Nom accessible du bouton son différent du texte visible (EN portrait)** — agent : **web-dev**
Constat : le bouton affiche « SFX ✓ » mais s'annonce « Sound: on » (`shortLbl`, l. 716 ; Lighthouse `label-content-name-mismatch`). En FR, « Son ✓ » / « Son : oui » passe.
Correction : dans `T.en`, remplacer `sndOnS:'SFX ✓', sndOffS:'SFX ✕'` par `'Sound ✓'` et `'Sound ✕'`. La largeur est proche de « Music ✕ », la ligne 1 tient dans 358 px. Vérifier à 390×844 en EN : aucun débordement, l'audit Lighthouse passe.

### Mineurs (n'empêchent pas la validation)

**m11. Nav du mode classique : « Mon CV » et la pastille active se ressemblent** — agent : **web-dev**
Les deux ont le même cadre doré (`.cnav a.cv` et `.cnav a.on`). Correction :
- `.cnav a.cv{background:var(--gold);color:#15131F}` : bouton plein, contraste très élevé ;
- `.cnav a.on{border-color:var(--mint);color:var(--fg);box-shadow:inset 0 -3px 0 var(--mint)}`.
Le CV devient une action et la pastille un repère. Pour « Journey » et « Contact » hors écran en portrait, le fondu suffit.

**U12. « Switch to landscape » rivalise avec « Play »** — agent : **web-dev**
Retirer `primary` de `#landBtn` (l. 369) et ajouter `.landbtn{border-style:dashed;color:var(--gold)}`.

**U16. Pas de retour au jeu depuis le mode classique** — agent : **web-dev**
Ajouter en tête de `.cnav` (après le CV en portrait) `<a href="#wrapgame" data-t="navPlay">▲ Jouer</a>` / « ▲ Play ».

**m9. « Achievements · 3 of 8 achievements »** — agent : **copywriter-recruteur**
Écrire `achCount` sans le nom : « 3 sur 8 » / « 3 of 8 ».

**U10. Manette** — agent : **web-dev**. Inchangé depuis le tour 0, faible priorité.

**m12. `img/nona-archi.svg` sans `width`/`height`** — agent : **perf-seo**.

**m3, m8** : inchangés, choix produit (langue selon le navigateur) à confirmer avec Haritiana.

## Ce qui a nettement progressé
- Le mobile portrait est désormais propre : barre sur 2 lignes, CV en tête, écran de fin compact en 2×2, panneau lisible avec « Close » encadré.
- Les modales ont un comportement homogène : `<dialog>` ou `inert`, Échap, clic extérieur, focus rendu.
- L'écran de fin met « Contact me » et « Resume (PDF) » en avant, au bon moment.
- Le style des boutons se rapproche du pixel art (coins 3-4 px, ombres dures) sans perte de lisibilité.

## Résumé (10 lignes)
1. Verdict : **REFUSÉ de peu**. 0 majeur, 2 moyens restants, tous deux rapides à corriger.
2. Les 4 majeurs du tour 0 (M1, M2, M3, U1) sont corrigés et vérifiés sur captures.
3. B1 (E au tactile) est corrigé : je l'ai revérifié avec de vrais appuis de 150 ms en portrait et en paysage.
4. M4 est corrigé : les tuiles de fin passent en 2×2 en portrait, toutes dans le dialogue.
5. Moyens corrigés : U4, U5, U6, U7, U8, ainsi que U11, U13 et U15.
6. U9 (game-designer, puis web-dev) : bulles lémurien et succès sur « E READ » et sur le panneau d'accueil. Déplacer le lémurien et mettre les bulles en file tant qu'un objet non lu est à portée.
7. m10 (web-dev) : EN portrait « SFX ✓ » annoncé « Sound: on » (WCAG 2.5.3, niveau A). Passer à « Sound ✓ / ✕ ».
8. Mineurs, web-dev : CV et pastille active indiscernables dans la nav (m11), bouton paysage trop fort (U12), pas de retour au jeu (U16).
9. Autres mineurs : « 3 of 8 achievements » (copywriter), SVG sans dimensions (perf-seo), manette (web-dev).
10. Après U9 et m10, je valide sans nouveau tour complet : une capture de l'arrivée au panneau d'accueil dans les 3 formats, plus l'audit Lighthouse, suffiront.
