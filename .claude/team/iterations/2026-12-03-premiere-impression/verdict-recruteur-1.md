# Verdict recruteur — tour 1

Point de vue : recruteur tech (Europe / Amérique du Nord), poste de développeur full-stack ou mobile, en remote ou avec relocalisation. Sources : `verdict-recruteur-0.md`, `test-1.md` (avec « Correctifs après test-1 »), captures `captures/1/`, `git diff ac7952a HEAD -- index.html`, texte FR/EN du mode classique et de « En bref ».

Hors notation, par consigne : les PDF du CV ne changent pas dans cette itération et aucune date de disponibilité n'est ajoutée sans Haritiana. Je les classe en **décisions à lui laisser**, pas en refus (voir la fin).

## En 10 secondes

- **Qui ?** Haritiana, développeur full-stack à Antananarivo. Comme au tour 0, l'intro est nette (`desktop-01-intro.png`).
- **Quel poste ?** **Maintenant clair.** L'intro dit « Full-stack developer (React Native · NestJS) & designer — open to a full-time remote role (UTC+3) or relocation ». Je connais la stack et le type de contrat, et je sais qu'il peut déménager ou travailler à distance. C'était ma question n°1 au tour 0, et la réponse est sur le premier écran, en FR comme en EN, et aussi sur mobile portrait (`mobile-01-intro-portrait.png`).
- **Crédible ?** Oui. Le site est propre, et l'en-tête plus « pixel » (ombres franches, coins droits) lui donne plus de caractère. Le panneau d'accueil dit honnêtement « Developer at RAZONE since 2025 », ce qui est mieux que de mettre en avant les 5 ans de design.

## En 3 minutes : ai-je mes preuves ?

| Ce que je cherche | Tour 0 | Tour 1 | Remarque |
|---|---|---|---|
| Poste visé | Non | **Oui** | Ligne de poste dans l'intro et en tête du mode classique (`desktop-06-classique-en/fr.png`, `mobile-05`). |
| Remote / relocalisation | Non | **Oui** | « open to a full-time remote role (UTC+3) or relocation ». |
| Disponibilité (date, préavis) | Non | Non | Décision à laisser à Haritiana (voir plus bas). |
| Projets concrets | Oui | **Oui, en premier** | Le mode classique ouvre sur « Flagship project · Nona », puis Projects. Les métiers sont triés « Dev, then design ». C'est exactement ce que je demandais. |
| Stack | Oui | Oui | Cohérente entre l'intro, « En bref » et le CV. |
| Rôle exact | CV | Mieux | Le panneau d'accueil dit « I built the Nona platform end to end ». |
| Résultats chiffrés | Oui | Oui | 10 microservices, 64 tests, 12 routes BFF, 45+ écrans, 4 stagiaires. |
| Années d'expérience dev | Flou | **Encore flou dans « En bref »** | `qPitch` met toujours « With 5 years of design behind me » en avant (`desktop-08-en-bref.png`). |
| Code lisible | Non | Non | Toujours aucun dépôt public ni étude de cas technique liés aux projets. |
| Contact | Oui | Oui | Écran de fin propre avec « Contact me » en bouton principal (`desktop-05-fin-niveau.png`). |
| CV | Oui | **Oui, partout** | « My resume » visible sur mobile portrait (placé en premier), dans la nav du mode classique et sur l'écran de fin. |

## Ce qui m'a fait perdre du temps ou agacé

1. **« En bref » n'a pas reçu la ligne de poste.** C'est le bouton « 30-second version », celui que je clique quand je suis pressé, donc **le chemin le plus probable pour un recruteur**. Or c'est justement l'écran qui n'a pas changé : `qRole` dit toujours « Full-stack developer and designer · Antananarivo, Madagascar », sans remote ni relocalisation. `qPitch` termine sur « 5 years of design ». Les « Quick facts » (`SEEK`) n'ont que Focus, Languages et UTC+3, sans carte « Looking for ». Le message est fort dans l'intro, puis disparaît dans le résumé. Je dois revenir en arrière pour le retrouver.
2. **Le bug tactile B1** (sur téléphone, le bouton E ouvrait puis refermait aussitôt chaque panneau). Le producteur l'a corrigé après test-1, et sa reproduction tactile passe. Mais aucun test indépendant ne l'a encore revérifié, et aucune capture prise sans contournement ne le prouve. Si un recruteur joue sur téléphone et ne voit rien s'ouvrir, il ferme l'onglet. Je ne le compte pas comme bloquant, mais il faut le confirmer.
3. **Le titre du panneau d'accueil**, « Haritiana, full-stack and designer », est bancal en anglais : il manque « developer ». C'est la première carte qu'on lit en jouant.
4. **Deux pastilles dorées dans la nav du mode classique** (m11) : « My resume » et la section active « Nona » ont le même style. Sur mobile, « Journey » et « Contact » démarrent hors écran. C'est petit, mais ça fait hésiter.
5. **Le pied de page sous le jeu** commence toujours par « sprites generated with SpriteCook ». Au tour 0, j'avais signalé qu'un recruteur pressé peut retenir « généré par IA ». Rien n'a changé.
6. Au démarrage, les bulles cachent encore le panneau d'accueil (m6) : « A lemur joins you! » couvre « FULL-STACK · DESIGN ». C'est mineur, mais c'est le premier contenu du jeu.

Ce qui s'est nettement amélioré : la ligne de poste, l'ordre du mode classique, la barre d'outils mobile complète, l'écran de fin lisible avec « Contact me » en bouton principal, et l'en-tête accessible (Accessibilité 100 dans Lighthouse).

## Est-ce que je le contacte ?

**Oui, pour un poste remote ou avec relocalisation, à un niveau confirmé junior ou intermédiaire.** Je sais maintenant ce qu'il cherche et comment il peut travailler, et la première chose que je lis dans le mode classique est son meilleur projet, mis en production. Ce qui m'empêche de dire « oui sans hésiter », c'est que le résumé de 30 secondes contredit un peu l'intro : il le présente comme développeur ET designer avec « 5 ans de design », et il oublie le remote. Comme il n'y a pas non plus de lien vers du code, je devrai poser des questions que le site aurait pu régler.

## Note : 7,5 / 10 (6,5 au tour 0)

## 3 corrections prioritaires

1. **copywriter-recruteur : porter la ligne de poste dans « En bref » et y corriger l'expérience.**
   Quoi : `qRole` → « Full-stack developer (React Native · NestJS) · Open to remote (UTC+3) or relocation » (et l'équivalent FR). Dans `qPitch`, remplacer « With 5 years of design behind me » par l'expérience dev réelle (« developer at RAZONE since 2025, after an intensive training in 2023-2024 ») et garder le design comme atout en fin de phrase. Ajouter dans `SEEK` une carte « LOOKING FOR / RECHERCHE » : « Full-time · remote (overlaps EU hours) or relocation ». Ne rien inventer sur la date.
   Où : `index.html`, dictionnaires FR et EN (`qRole`, `qPitch`), tableau `SEEK` (ligne 549).

2. **tester : revérifier B1 et M4 sur le commit `1b6ef41`, sans contournement.**
   Quoi : refaire la reproduction tactile (doigt posé 120 ms sur E) en 390×844 et 844×390. Prendre de nouvelles captures `mobile-04` et `mobile-08` sans `page.tap()`, et `mobile-10` avec les 4 tuiles visibles. Vérifier aussi qu'un clic de souris à l'extérieur ferme toujours le panneau.
   Où : `captures/2/`, `test-2.md`.

3. **web-dev (avec copywriter-recruteur pour le texte) : nettoyer la première lecture.**
   Quoi :
   - Titre du panneau d'accueil : « Haritiana, full-stack developer & designer » (EN) et « Haritiana, développeur full-stack et designer » (FR).
   - Nav du mode classique (m11) : style différent pour « My resume » (bouton plein ou icône PDF) que pour la pastille active.
   - Pied de page : mettre d'abord « World and engine written in JavaScript, no library », puis le crédit SpriteCook.
   - Bulles de démarrage (m6) : décaler la bulle du lémurien pour qu'elle ne couvre pas le panneau d'accueil.
   Où : `index.html`, titre du panneau `home` dans les dictionnaires FR et EN, `.cnav a.cv`, texte du pied de page sous `#stage`, position des bulles de succès.

Bonus (hors top 3) : lier un dépôt public ou une courte étude de cas technique, par exemple la migration vers le BFF ou l'audit IDOR (agent copywriter-recruteur, section Nona). Ajouter `width`/`height` à `img/nona-archi.svg` (perf-seo).

## Décisions à laisser à Haritiana (non comptées)

- **Date de disponibilité et préavis** : à ajouter dans la carte `SEEK` « Looking for » et dans les CV quand il les donnera.
- **CV en 3 pages** : je recommande toujours 2 pages, en regroupant photographe, caméraman et GDC en une ligne « Design & media freelance », avec la ligne de poste et remote/relocalisation en tête. Les PDF ne changent pas dans cette itération.
- **« & designer » dans le titre** : je préférerais « Full-stack developer » seul, avec le design comme atout. C'est un choix de positionnement qui lui revient : le garder reste défendable si les postes visés sont orientés produit ou front.

## Verdict : REFUSÉ (7,5/10 < 8)

Le site est presque au niveau. La correction 1 (texte seul dans « En bref ») et la confirmation de B1 suffiraient probablement à passer 8.
