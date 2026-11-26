# Journal des versions

## [2.0.0] Industrialisation
### Modifié
- Code déplacé dans `src/solvency2`, lancé par `python -m solvency2.runAll` ; sorties dans `outputs/`.
- Projet 100 % Python : le code R est retiré du dépôt.
- camelCase intégral (`semesterLabels`, `qualityLog`, `probDefault`, `mortalityTables`).
### Ajouté
- Journal d'exécution horodaté, tests unitaires (Smith-Wilson, facteurs de spread, agrégation), `ruff`, intégration continue.
- Documentation de mission, méthodologie, journal des décisions, rapport de la fonction actuarielle, cartographie réglementaire, note de synthèse.
### Vérifié
- Non-régression : 44 tables de résultats identiques à la version 1.0.
