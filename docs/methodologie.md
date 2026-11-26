# Méthodologie détaillée

## 1. Courbe des taux
- **Méthode de Smith-Wilson** : ajustement exact des points liquides (dernier point liquide, LLP, à 20 ans pour l'euro), puis extrapolation qui converge vers l'UFR (3,30 %) en 40 ans.
- **α** : le plus petit α ≥ 0,05 tel que le forward à 60 ans soit à moins de 1 pb de l'UFR.
- **VA** (14 pb) : ajoutée aux taux liquides avant extrapolation.
- **Validation 2021** :
  - avec les points liquides publiés, l'écart maximal est de 0,34 pb sur 150 ans (α recalculé 0,1329, contre 0,1328 publié) ;
  - avec seulement 4 points, il monte à 13,3 pb, ce qui quantifie la limite D01.

## 2. Best estimate
| Ligne d'activité | Méthode | BE brut |
|---|---|---:|
| Frais médicaux, individuel | Chain Ladder + provision pour primes (S/P 74 %) | 7,4 M€ |
| Frais médicaux, collectif | idem (S/P 85 %) | 12,6 M€ |
| Perte de revenus (arrêts futurs + IBNR) | Chain Ladder sur les nombres × coût moyen | 1,7 M€ |
| Rentes en cours (incapacité, invalidité) | projection mensuelle multi-états | 88,3 M€ |
| Décès | IBNR + primes ; quote-part 50 % | 1,1 M€ brut, 0,8 M€ net |

- **Erreur de Mack** sur les sinistres santé : 2,0 M€.
- **Effet de l'actualisation** : −17,8 M€. **Effet de la VA** : −0,7 M€.
- **Ajustement pour défaut du réassureur** : $\max(0{,}5\,\frac{PD}{1-PD}\,\text{Dur}\,\text{Recov}, 0)$, négligeable (34 €).

## 3. SCR de souscription
- **Santé NSLT, primes et réserves** : $3\,\sigma\,V$, avec un σ combiné obtenu à partir des σ de primes et de réserves par ligne d'activité (corrélation 0,5).
  - Frais médicaux : σ primes 5 %, σ réserves 5,7 %.
  - Perte de revenus : 8,5 % et 14 %.
- **Santé SLT** : chocs sur le BE (mortalité +15 %, longévité −20 %, incidence +35 % puis +25 %, reprises −20 %, frais +10 % et +1 pt d'inflation, révision +4 %), agrégés par la matrice de l'art. 151.
- **Catastrophe santé** : accident de masse, concentration d'accidents, pandémie (annexe XVI).
- **Agrégation santé** : corrélations SLT/NSLT 0,5 ; SLT/CAT 0,25 ; NSLT/CAT 0,25.

## 4. Marché, contrepartie, agrégation
- **Spread** (art. 176) : le facteur dépend de l'échelon de qualité de crédit (CQS) et de la duration. Exemples :
  - CQS 0, duration 5 : 4,5 % ;
  - CQS 3, duration 10 : 20 %.

  Les obligations d'États de l'Union en euros sont exemptées.
- **Corrélation taux-autres** : A = 0 si le choc de hausse est retenu, 0,5 sinon (art. 164).
- **BSCR** = $\sqrt{\sum_{ij}\rho_{ij} SCR_i SCR_j}$ (annexe IV). On y ajoute l'opérationnel = min(30 % BSCR, max(primes, provisions)) et l'ajustement pour impôts différés (art. 207).
- **MCR** : formule linéaire bornée par le corridor de 25 à 45 % du SCR, avec le plancher absolu.
- **Marge de risque** : $RM = CoC\sum_t \frac{SCR_t}{(1+r_{t+1})^{t+1}}$ avec CoC = 6 %. Le SCR de référence est projeté année par année, au rythme de l'écoulement des provisions.

## 5. Bilan et fonds propres
- **Excédent de l'actif sur le passif** : 98,4 M€.
- **Fonds propres de base** : 105,9 M€.
- **Limites de tiering** : Tier 2 + Tier 3 ≤ 50 % du SCR ; Tier 3 ≤ 15 % du SCR ; pour le MCR, Tier 2 ≤ 20 %.
- Les états réglementaires sont produits au format QRT dans `outputs/tables/e5Qrt*.csv`.
