# Rapport — itération « Première impression » (2026-12-03)

## Résultat
| Juge | Tour 0 | Tour 1 | Tour 2 |
|---|---|---|---|
| judge-recruteur | 6,5/10 refusé | 7,5/10 refusé | **8/10 validé** |
| art-director-judge | 3/3/3/3/3 refusé | 4/3/3/3/3 refusé | **4/4/4/4/4 validé** |
| ux-ui-reviewer | refusé (4 majeurs) | refusé de peu | **validé** |

Tests finaux : aucun bug bloquant ni majeur, aucune régression, 60 i/s dans les 3 formats, Lighthouse mobile Performance 97–98, Accessibilité 100, Bonnes pratiques 96, SEO 100.

## Ce qui a changé
- Message recruteur : poste visé « full-stack (React Native · NestJS) & designer, CDI en remote (UTC+3) ou avec relocalisation » dans l'intro, « En bref » (carte Recherche) et en tête du mode classique, FR/EN. Mode classique réordonné : Nona et projets dev d'abord.
- Mobile : barre d'outils complète en portrait, pad qui ne recouvre plus le mode classique, panneaux qui ne se referment plus au toucher (bug existant en paysage, corrigé), écran de fin entier dans tous les formats.
- Interface au style pixel : coins 3–4 px, bords pleins, ombres dures, menu Options, nav du mode classique (CV doré plein, section active soulignée, lien Rejouer), crédits déplacés en pied de page, halo du soleil pixelisé.
- Accessibilité : header/h1/main, lien d'évitement, dialog pour l'écran de fin, inert et focus rendu, contraste des succès, cibles de 44 px, libellés cohérents avec les noms accessibles.
- Jeu : pas de bulle avant le premier déplacement et 6 s, bulles en file et à un emplacement fixe, lémurien après le panneau d'accueil.

## Points mineurs restants (prochain chantier)
- Preuve de code : courte étude de cas (BFF Nona ou audit IDOR) et lien GitHub dans « En bref ».
- Cartes « Infos pratiques » de « En bref » encore un peu « tableau de bord » ; sous-titre 8 px du panneau d'accueil peu net en portrait.
- Bulle du villageois qui passe sous le héros au saut ; nav du mode classique qui défile en portrait ; focus après « ▶ Rejouer » ; SVG d'architecture sans dimensions ; meta description non traduite ; manette non gérée.

## Décisions pour Haritiana
- Date de disponibilité et préavis à afficher ou non.
- CV PDF en 3 pages (le recruteur conseille 2).
- Garder « & designer » dans le titre.
