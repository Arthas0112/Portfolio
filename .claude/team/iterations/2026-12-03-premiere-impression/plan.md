# Itération « Première impression » — 2026-12-03

Objectif : qu'un recruteur tech à l'étranger comprenne en 10 s le poste visé et trouve en 3 min tout ce qu'il faut, sur ordinateur comme sur mobile, sans rien perdre de l'identité pixel art.

Critères de réussite : aucun bug majeur au test ; art-director-judge ≥ 4 partout ; ux-ui-reviewer VALIDÉ ; judge-recruteur ≥ 8/10.

## Tour 1 — web-dev
1. M1 : écran de fin `#end` hors du contexte `.stage` (container-type) ou en `<dialog>`, compact, ouvert en haut, focus sans défilement, clic extérieur et Échap ferment, focus rendu.
2. M3 : barre d'outils et `.cnav` lisibles en 390×844 (2 lignes ou menu), CV en tête.
3. U1 : le pad tactile ne recouvre plus le mode classique en paysage.
4. M2 : `header`, `h1`, `main`, lien d'évitement.
5. Recruteur : ligne « poste visé + remote/relocalisation » dans l'intro et en tête du mode classique ; mode classique réordonné (Nona et projets dev avant design, photo, vidéo).
6. Petits bugs : pastille active du mode classique, « 21 lieux » → 22, « Chargement du monde » traduit, « Resume » → « My resume » / « Resume (PDF) ».
7. Accessibilité : contraste des succès verrouillés, cibles tactiles ≥ 44 px, `inert` pendant les modales, état appuyé du pad, `prefers-reduced-motion` sans saut vers le mode classique.
8. Direction artistique : interface plus proche du pixel art (coins 2–4 px, bords pleins, ombres dures décalées au lieu des ombres floues), sans toucher au monde du jeu.

## Tour 2 — web-dev (dernier tour)
Contenu (copywriter, faits déjà présents sur le site uniquement) :
1. « En bref » : `qRole` FR « Développeur full-stack (React Native · NestJS) · remote ou relocalisation » / EN « Full-stack developer (React Native · NestJS) · remote or relocation » ; `qPitch` centré sur l'expérience dev (RAZONE depuis 2025, Nona) au lieu de « 5 ans de design » ; carte « Recherche / Looking for » dans `SEEK` : CDI en remote (UTC+3) ou avec relocalisation.
2. Titre du panneau d'accueil : « développeur full-stack et designer » / « full-stack developer & designer ».
3. « 3 succès sur 8 » → « Succès · 3/8 » (EN « Achievements · 3/8 »).
4. Bouton son : « Son ✓ / Son ✕ » et « Sound ✓ / Sound ✕ » (le libellé visible correspond au nom accessible).
Interface :
5. Sur ordinateur et en paysage, Son, Musique, Plein écran et Personnage dans un bouton « Options » (menu déroulant au style pixel, clavier et Échap). Bouton « Passer en paysage » en contour. Pas de sous-titres sur les choix secondaires de l'intro.
6. `.cnav` : le lien CV se distingue de la pastille active (CV plein doré, section active soulignée). Lien « ▶ Rejouer / Play » pour revenir au jeu depuis le mode classique.
7. `.stbtn` coins 4 px et ombre dure ; HUD sous 620 px coins 3 px. Crédit SpriteCook et « moteur en JavaScript » déplacés de `.hint` vers le pied de page.
Jeu :
8. Aucune bulle de succès ni arrivée du lémurien avant le premier déplacement et 6 s de jeu ; jamais pendant qu'un objet non lu est à portée ; bulles à un emplacement fixe sous la HUD. Le lémurien n'apparaît qu'après le premier panneau.
9. Texte du panneau d'accueil dessiné sur le canvas lisible (contraste ≥ 4,5:1, lettres plus grosses et foncées) ou supprimé s'il fait doublon avec l'invite.
