# Cartographie réglementaire : Solvabilité II

| Thème | Texte | Où dans le projet |
|---|---|---|
| Valorisation actif / passif | Directive 2009/138/CE art. 75-77 | `balanceSheet.py`, `bestEstimate.py` |
| Limite des contrats | règlement délégué 2015/35 art. 18 | `bestEstimate.py` |
| Segmentation (lignes d'activité) | règlement délégué annexe I | `bestEstimate.py` |
| Marge de risque (coût du capital 6 %) | règlement délégué art. 37-39 | `marketScr.riskMargin` |
| Santé NSLT : primes, réserves, rachat | art. 146-150, annexe XIV | `underwritingScr.py` |
| Santé SLT | art. 151-159 | `underwritingScr.py` |
| Catastrophe santé | art. 160-163, annexe XVI | `underwritingScr.healthCat` |
| Vie | art. 136-143 | `underwritingScr.py` |
| Marché : taux, actions, immobilier, spread, change, concentration | art. 164-188 | `marketScr.py` |
| Contrepartie | art. 189-202 | `marketScr.counterpartyType1` |
| Opérationnel | art. 204 | `marketScr.py` |
| Ajustement pour impôts différés | art. 207 | `marketScr.py` |
| BSCR (annexe IV), SCR, MCR | Directive art. 100-104 et 128-129 ; règlement délégué art. 248-251 | `marketScr.py` |
| Fonds propres et tiering | art. 69-82 | `balanceSheet.ownFunds` |
| QRT | règlement d'exécution 2023/894 | `balanceSheet.py` |
| ORSA | Directive art. 45 | `balanceSheet.py` |
