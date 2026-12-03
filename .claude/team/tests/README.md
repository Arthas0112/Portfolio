# Kit de test du portfolio

Lancement depuis la racine du dépôt :

```bash
.claude/team/tests/run.sh <dossier-de-sortie> [all|rapide|<script.py>]
```

- `all` (≈ 5 min) : parcours ordinateur complet 22/22 (`desk.py`), mobile portrait et paysage (`mob.py port|land`), toucher réel sur le bouton E (`touch.py`), menu Options (`opt.py`), arrivée au premier panneau et bulles (`arr.py`), images/s et chargement (`fps.py`), Lighthouse mobile.
- `rapide` (≈ 1 min) : `fps.py` et `touch.py`.
- Un script seul : `run.sh /tmp/t mob.py`.

Chaque script écrit un journal `.log` (JSON et lignes de vérification) et des captures PNG dans le dossier de sortie. Les scripts injectent `window.__T` dans la page servie pour lire l'état du jeu ; le dépôt n'est pas modifié.

Prérequis : Python avec Playwright, Chrome à `/usr/bin/google-chrome`. Variables : `PORT` (8080 par défaut), `TEST_URL`, `TEST_OUT`.

Quand une fonctionnalité change (nouveau panneau, nouveau bouton), mettre à jour le script concerné plutôt que d'en écrire un nouveau.
