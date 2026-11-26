# Rapport de la fonction actuarielle (synthèse)

**Avis sur les provisions techniques** : méthodes appropriées ; fiabilité **limitée par les données générées**.

| # | Constat | Sévérité | Recommandation |
|---|---|:---:|---|
| S-01 | Portefeuilles et sinistralité générés | **Élevé** | Rejouer sur les données de gestion réelles (même code, contrôles qualité inchangés) |
| S-02 | Tables de maintien paramétriques | **Élevé** | Tables BCAC ou tables d'expérience certifiées par un actuaire indépendant |
| S-03 | Courbe 2026 reconstruite à partir de 4 points (6,8 pb sur le 30 ans) | Moyen | Utiliser le fichier EIOPA mensuel complet |
| S-04 | Ajustement symétrique actions fixé à 0 | Moyen | Valeur EIOPA publiée au 30/06/2026 |
| S-05 | Ajustement pour impôts différés sans test de recouvrabilité | Faible | Plan d'affaires pour justifier un ajustement plus élevé (art. 207) |
| S-06 | Abattement de mortalité de 40 % des actifs non justifié par l'expérience | Moyen | Suivi de la mortalité observée sur 3 ans |
| S-07 | Courbe validée sur le fichier officiel (0,34 pb), chocs de taux validés, contre-calcul complet en R réconcilié avec Python (écarts < 1e-12 sur les provisions et le SCR ; 1e-5 au plus sur la courbe, tolérance de résolution de α) | Point fort | |
