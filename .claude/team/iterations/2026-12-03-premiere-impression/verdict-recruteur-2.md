# Verdict recruteur — tour 2 (dernier tour)

Point de vue : recruteur tech (Europe / Amérique du Nord), poste de développeur full-stack ou mobile, en remote ou avec relocalisation. Sources : `verdict-recruteur-1.md`, `test-2.md`, captures `captures/2/` (intro, « En bref » FR et EN, mode classique ordinateur et portrait, panneau d'accueil, écran de fin, panneau mobile au vrai toucher), `git diff 1b6ef41 HEAD -- index.html` (commit `3a239dd`).

Hors notation, par consigne : la date de disponibilité, le préavis et les PDF du CV sont des décisions laissées à Haritiana.

## En 10 secondes

- **Qui ?** Haritiana Ranaivojaona, développeur full-stack chez RAZONE à Antananarivo (UTC+3).
- **Quel poste ?** Un CDI de développeur full-stack (React Native · NestJS), en remote ou avec relocalisation. Le message est désormais **le même partout** : intro (`desktop-01-intro.png`), en-tête du mode classique (`desktop-06-classique-en.png`) et surtout « En bref » (`desktop-08-en-bref*.png`), qui était le trou du tour 1.
- **Crédible ?** Oui. Le pitch de 30 secondes commence par « Full-stack developer at RAZONE since 2025, I built the Nona platform end to end », cite le Play Store et présente le design comme un atout. Les « 5 ans de design » ont disparu du résumé et ne brouillent plus l'expérience dev. Les chiffres (10 microservices, 64 tests, 12 routes BFF, 45+ écrans, 4 stagiaires) sont précis et vérifiables en entretien.

## En 3 minutes : ai-je mes preuves ?

| Ce que je cherche | Tour 1 | Tour 2 | Remarque |
|---|---|---|---|
| Poste visé | Oui | **Oui, partout** | Ligne de poste dans « En bref » (`qRole`), en FR comme en EN. |
| Remote / relocalisation | Oui (intro) | **Oui, partout** | Première carte « LOOKING FOR / RECHERCHE » : « Full-time role, remote (UTC+3) or with relocation ». |
| Disponibilité | Non | Non | Décision laissée à Haritiana, hors note. |
| Projets concrets | Oui | Oui | Le mode classique ouvre sur « Flagship project · Nona ». |
| Stack | Oui | Oui | Cohérente entre l'intro, « En bref », la carte Focus et le CV. |
| Rôle exact | Mieux | **Oui** | « I built the Nona platform end to end », dans l'accueil et dans « En bref ». |
| Expérience dev | Flou | **Clair** | RAZONE depuis 2025 ; le design passe au second plan. |
| Résultats chiffrés | Oui | Oui | Inchangés. |
| Code lisible | Non | Non | Seulement le profil GitHub dans Contact ; aucun dépôt ni étude de cas reliés à Nona. |
| Contact | Oui | Oui | « Contact me » reste le bouton principal de l'écran de fin (`desktop-05-fin-niveau.png`). |
| CV | Oui | Oui | « My resume » en doré plein, qu'on ne confond plus avec la section active. |
| Mobile fiable | À confirmer | **Confirmé** | B1 corrigé au vrai toucher, de 40 à 900 ms, en portrait et en paysage (`mobile-04`, `mobile-08`) ; écran de fin entier en portrait (`mobile-10`). |

## Ce qui m'a encore fait perdre du temps ou agacé

Rien de bloquant. Quelques détails :

1. **Aucune preuve de code.** C'est la seule vraie question que le site me laisse. Le lien GitHub n'apparaît qu'en fin de parcours, et rien ne montre un extrait d'architecture, une PR ou une étude de cas (migration BFF, audit IDOR). Pour un profil à 1-2 ans d'expérience dev, c'est ce qui ferait passer de « je l'appelle » à « je le pousse au hiring manager ».
2. **« Malagasy (natif) » dans la version FR** de la carte Langues : c'est de l'anglais dans le texte français. Il faut écrire « malgache (langue maternelle) ». C'est une coquille visible dans l'écran le plus lu.
3. **Nav du mode classique en portrait** (m11) : « Crafts » est coupé et « Journey » et « Contact » sont hors écran au départ (`mobile-05-classique-en-portrait.png`). Le fondu aide, mais sur téléphone il faut deviner qu'on peut faire défiler.
4. **Petits défauts de jeu** : la bulle « A lemur joins you! » ne dure qu'environ 0,8 s (m13). En paysage, le menu Options reste ouvert tant qu'on garde le doigt sur le pad (m14). Sur `desktop-04-panneau-1.png`, on voit encore la bulle du lémurien derrière le panneau d'accueil. Un recruteur ne s'y arrêtera pas.
5. **Le pied de page** commence enfin par « Monde et moteur codés à la main en JavaScript » : point réglé.

Ce qui s'est nettement amélioré : « En bref » est maintenant la meilleure page du site pour un recruteur pressé. Le panneau d'accueil a un titre correct (« full-stack developer & designer »). La nav du mode classique est lisible (Play, section active en menthe, CV en doré). L'en-tête est allégé par le menu Options. Le tactile est fiable.

## Est-ce que je le contacte ?

**Oui.** Pour un poste de développeur full-stack ou mobile (React Native / NestJS), junior confirmé à intermédiaire, en remote compatible avec les horaires européens ou avec relocalisation. En moins de 30 secondes, je sais ce qu'il cherche, où il est, ce qu'il a livré et comment le joindre. Le jeu donne envie d'en parler en entretien sans gêner le chemin rapide. En premier appel, je poserais trois questions : sa disponibilité et son préavis, sa part personnelle dans le code de Nona, et un exemple de code à montrer.

## Note : 8 / 10 (7,5 au tour 1, 6,5 au tour 0)

## 3 corrections prioritaires (pour un prochain chantier)

1. **copywriter-recruteur : ajouter une preuve de code.**
   Quoi : dans la section Nona (jeu et mode classique), ajouter une carte « Under the hood / Sous le capot » avec une courte étude de cas (problème, décision, résultat chiffré), par exemple la migration de 12 routes vers le BFF ou l'audit IDOR. La lier à un dépôt public, un extrait ou un schéma (`img/nona-archi.svg` existe déjà). Mettre aussi le lien GitHub dans « En bref ». Ne rien publier de confidentiel sans l'accord de Haritiana et de RAZONE.
   Où : `index.html`, contenus Nona FR et EN, boutons de « En bref ».

2. **copywriter-recruteur : corriger « Malagasy (natif) ».**
   Quoi : remplacer par « malgache (langue maternelle) » dans la carte LANGUES en FR. Relire tous les textes FR à la recherche d'autres mots anglais restés en place.
   Où : `index.html`, tableau `SEEK`, troisième entrée, clé `fr`.

3. **web-dev : finir les détails mobiles et les bulles.**
   Quoi :
   - m11 : en portrait, passer la nav du mode classique sur 2 lignes (`flex-wrap`), ou ne garder que CV, Nona, Projets et Contact.
   - m14 : fermer le menu Options dès le `pointerdown` sur le pad.
   - m13 : mettre la bulle de succès en file d'attente pour qu'elle ne remplace pas « A lemur joins you! » avant 2,6 s.
   - Donner à `img/nona-archi.svg` un `width` et un `height` (m12).
   Où : `index.html`, CSS `.cnav` (media 560px), gestion du pad et de `#optMenu`, `toast()` et `award()`.

## Décisions à laisser à Haritiana (non comptées)

- **Date de disponibilité et préavis** : à ajouter dans la carte « LOOKING FOR / RECHERCHE » et dans les CV quand il les donnera. C'est la première question que je lui poserai.
- **CV en 3 pages** : je recommande toujours 2 pages, avec la ligne de poste et remote/relocalisation en tête.
- **« & designer » dans le titre** : c'est défendable maintenant que « En bref » est centré sur le développement. Ça reste son choix de positionnement.

## Verdict : VALIDÉ (8/10)

Le chemin du recruteur pressé (intro, puis « En bref », CV et contact) est cohérent, rapide et crédible, sur ordinateur comme sur mobile. Ce qui reste concerne la preuve technique et le polissage, pas la première impression.
