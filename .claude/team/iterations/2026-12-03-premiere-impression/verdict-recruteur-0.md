# Verdict recruteur — tour 0 (état initial)

Point de vue : recruteur tech (Europe / Amérique du Nord) qui reçoit le lien dans une candidature pour un poste de développeur full-stack ou mobile, en remote ou avec relocalisation. Sources : `test-0.md`, captures `captures/0/`, texte de `index.html` (FR et EN), `cv/` (FR et EN, 3 pages chacun).

## En 10 secondes

- **Qui ?** Haritiana, « Full-stack developer and designer », basé à Antananarivo. Je le comprends tout de suite : l'intro est nette, le titre est lisible et les trois boutons (Play / 30-second version / Classic view) me laissent choisir. C'est bien fait.
- **Quel poste ?** Pas clair. « Developer **and designer** » et un panneau « FULL STACK · DESIGN · GAME » me laissent hésiter : développeur, designer, game dev ? Pour un poste dev, le « and designer » brouille le message au lieu de l'enrichir.
- **Crédible ?** Oui, plutôt. Le site est soigné, rapide, sans bug visible à l'ouverture, et il dit « engine written in JavaScript, no library ». Ça prouve déjà un savoir-faire front. Mais un portfolio-jeu reste un pari : certains recruteurs adorent, d'autres le ferment. Ici, le « 30-second version » le sauve.

## En 3 minutes : ai-je mes preuves ?

| Ce que je cherche | Trouvé ? | Où / remarque |
|---|---|---|
| Projets concrets | Oui | Nona (Play Store, nona.razone.mg), MiaraDia, Autohub, 3R Studio. Captures d'écran réelles. |
| Stack | Oui | React Native, NestJS, Kafka, Redis, PostgreSQL, MongoDB, Docker, GitLab CI. Cohérente du site au CV. |
| Rôle exact | Oui, dans le CV | Le CV est excellent : « Built Nona end to end », BFF, audit sécurité IDOR, k6 400 VU, Grafana après une panne Kafka. Sur le site, c'est plus dilué. |
| Résultats chiffrés | Oui | « En bref » : 10 microservices, 64 tests, 12 routes migrées, 4 stagiaires. Bon réflexe. |
| Années d'expérience dev | Flou | Le site dit « 5 years of design ». Je dois aller dans le CV pour voir que le dev pro commence en avril 2025 (plus formation 2023-2024). Je me sens un peu manipulé par le « 5 ans » en avant. |
| **Disponibilité / remote / relocalisation** | **Non** | Rien nulle part, ni sur le site ni dans le CV. Seulement « UTC+3, Based in Antananarivo ». C'est **ma première question** pour un candidat hors UE/US, et je n'ai pas la réponse. |
| Poste visé | Non | Aucun « Looking for… ». |
| Code lisible | Non | Lien GitHub vers le profil seulement, aucun dépôt ni étude de cas technique liés aux projets. |
| Contact | Oui | E-mail, LinkedIn, GitHub, formulaire, bouton « Contact me ». Téléphone dans le CV. |
| CV | Oui | Bouton « Resume » doré visible sur desktop, PDF FR et EN qui répondent. Mais 3 pages, avec photographe et caméraman de conférence : trop long, ça dilue le profil dev. |

## Ce qui m'a fait perdre du temps ou agacé

1. **Le mode classique commence par le design.** « Level 1 · Crafts » : Adobe design, Photographer, Video editor, puis des logos de fromage (Tiasoa). Pour un poste de développeur, la première chose que je lis est hors sujet. Nona, son meilleur argument, n'arrive qu'en niveau 2.
2. **Aucune ligne sur la disponibilité ni sur remote/relocalisation.** Je dois écrire pour le savoir. C'est le frein n°1 pour un candidat à Madagascar.
3. **Sur mobile (portrait)**, la barre du haut est coupée : je vois « Resume / FR / Sound: on / Mu… » mais pas « At a glance » ni « Classic view ». Beaucoup de recruteurs ouvrent les liens sur leur téléphone entre deux appels. Le bouton « Switch to landscape » me demande en plus de tourner mon téléphone.
4. **La nav du mode classique** surligne « Contact » alors que je suis en haut, sur « Crafts » (m4). Petit, mais ça fait brouillon.
5. **L'écran de fin** s'ouvre coupé en haut (M1), et les succès disent « 21 places » à côté de « 22/22 ». Si je joue jusqu'au bout, c'est la récompense, et elle est abîmée.
6. Barre d'outils chargée (Sound, Music, Full screen, Character…) : 8 boutons avant le contenu, dont 4 qui ne me servent à rien.
7. Le pied de page « sprites generated with SpriteCook » est honnête, mais c'est la phrase qu'on lit juste sous le jeu. Un recruteur pressé peut retenir « généré par IA ».

## Est-ce que je le contacte ?

**Peut-être, plutôt oui si le poste est en remote.** Le CV est vraiment solide pour un profil à environ 1,5 an d'expérience pro : il a livré, mis en production, sécurisé, testé en charge et surveillé une vraie plateforme, ce qu'on voit rarement à ce niveau. Le portfolio montre de la créativité et du soin. Mais le site ne me dit ni ce qu'il cherche, ni s'il peut travailler en remote ou déménager, ni quand il est disponible. Et il me met d'abord sous les yeux du graphisme et de la photo. Résultat : je dois creuser au lieu d'appeler.

## Note : 6,5 / 10

## 3 corrections prioritaires

1. **copywriter-recruteur : dire le poste visé et la disponibilité.**
   Quoi : ajouter une ligne « Looking for » du type « Full-stack / React Native developer · Open to remote (UTC+3, overlaps EU hours) or relocation · Available: <à confirmer par Haritiana> ». Recentrer le rôle sur « Full-stack developer (React Native · NestJS) », avec le design comme atout, et non « developer and designer ». Remplacer « 5 years of design » en avant par l'expérience dev réelle.
   Où : `introText` (FR/EN), `qRole` et `qPitch` (« En bref »), tableau `SEEK` (ajouter une carte « Disponibilité / Availability »), en-tête du mode classique, et même ligne en tête des deux CV.
   Ne rien inventer : la date de disponibilité et le préavis doivent venir d'Haritiana.

2. **web-dev : mettre le développement en premier dans le mode classique.**
   Quoi : ordre Nona puis Projets (MiaraDia, Autohub, 3R Studio), puis métiers dev (Frontend, Mobile, Backend), et seulement ensuite Design, Photo, Vidéo. Placer le bloc « En bref » (chiffres et Quick facts) juste sous le titre du mode classique, en `<h1>` dans un `<main>` (corrige aussi M2). Corriger la pastille active (m4).
   Où : `index.html`, `section#classique` (ordre des `h3` `#s-metiers`, `#s-nona`, `#s-projets`) et tableau des métiers (bloc design/photo/vidéo avant Frontend/Backend).

3. **web-dev : rendre « En bref », « Mode classique » et « CV » visibles sur mobile portrait.**
   Quoi : en 390×844, la barre `.tools` ne montre que Resume, FR et Sound. Mettre « At a glance », « Resume » et « Classic view » en premier, et déplacer Son, Musique, Plein écran et Personnage dans un menu ou une icône. Même correction pour la nav du mode classique (« Con… » coupé, bouton CV invisible). Corriger au passage l'écran de fin coupé (M1) et « 21 lieux » (m1).
   Où : `index.html`, `.tools` et la nav sticky du mode classique (media query portrait), `#end` dans `#stage`.

Bonus (hors top 3) : réduire les CV à 2 pages (regrouper photographe, caméraman et GDC en une ligne « Design & media freelance ») et ajouter un lien vers un dépôt public ou une courte étude de cas technique (Nona BFF ou audit sécurité).

## Verdict : REFUSÉ (6,5/10 < 8)
