---
description: Lance l'équipe d'agents du portfolio sur une demande, en boucle jusqu'à validation des juges (3 tours maximum)
argument-hint: <ce qu'il faut faire>
---
Demande : $ARGUMENTS

Utilise l'agent `producer` pour traiter cette demande en suivant `.claude/team/guide.md` :
1. Plan de l'itération et branche `equipe/<sujet>`.
2. Production par les agents concernés.
3. Test par `tester`.
4. Jugement par `art-director-judge` et, selon le sujet, `ux-ui-reviewer` et `judge-recruteur`.
5. Corrections et nouveau tour si un juge refuse, 3 tours au maximum.
6. Rapport et pull request vers `main`, sans fusionner.

Termine en résumant en quelques lignes ce qui a été fait, les verdicts et les décisions qui restent à Haritiana.
