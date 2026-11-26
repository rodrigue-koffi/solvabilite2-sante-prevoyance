# Solvency II for a health and protection insurer

Solvency II reporting as at 30/06/2026 for a fictitious mutual insurer, the Mutuelle Santé Prévoyance Fictive (MSPF), carried out as a simulated engagement.
The portfolios cover medical expenses (individual and group) and group income protection (temporary and permanent disability, death).
The calculation chain runs from the EIOPA curve to the Solvency II balance sheet, coverage ratios, quantitative reporting templates (QRT) and the ORSA.

Detailed documentation, code comments and the committee memo are in French.

- **Reporting date**: 30/06/2026
- **Full run**: `cd src && python -m solvency2.runAll` (about 1 min)
- **Tests**: 6 unit tests, `ruff`, GitHub Actions continuous integration
- **Documentation (FR)**: [`docs/`](docs): engagement letter, methodology, decision log, actuarial function report, regulatory mapping
- **Committee memo (FR)**: [`presentation/noteComiteSolvabilite.pdf`](presentation/noteComiteSolvabilite.pdf)

---

## 1. Key results

- **SCR**: **EUR 50.4m**
- **SCR coverage ratio**: **210%**
- **MCR / MCR coverage ratio**: EUR 12.6m / 798%
- **Eligible own funds (Tier 1: 98.0m; Tier 2: 7.5m; Tier 3: 0.4m)**: EUR 105.9m
- **Net best estimate**: EUR 110.8m, of which disability annuities in payment: 88.3m
- **Risk margin (6% cost of capital, SCR projected year by year)**: EUR 3.2m
- **Curve validation (Smith-Wilson against the official 2021 EIOPA file)**: maximum gap 0.34 bp

### SCR breakdown

- **Health (NSLT 26.2 · SLT 8.2 · catastrophe 8.4, aggregated)**: EUR 34.3m
- **Market (spread 10.5 · equity 8.0 · interest rate 6.6 · property 3.3 · currency 0.9 · concentration 0.8)**: EUR 21.0m
- **Counterparty default**: EUR 1.9m
- **Life (mortality)**: EUR 1.9m
- **Diversification**: EUR −13.7m
- **BSCR**: **EUR 45.4m**
- **Operational**: EUR 5.0m
- **SCR**: **EUR 50.4m**

### Solvency ratio sensitivities

```text
Sensitivity                     Change in ratio
------------------------------  ---------------
Equity −25%                            −7.5 pts
Credit spreads +50 bp                  −5.4 pts
Health loss ratio +5 pts               −5.2 pts
Rates +50 bp / −50 bp           −4.5 / +4.8 pts
Disability recovery rates −20%         −3.5 pts
Without volatility adjustment           −1.1 pt
```

### ORSA 2026-2029
- Base scenario: the ratio rises from 210% to 234%.
- Adverse scenario: low point of 206% in 2027, then 223% in 2029.
- The ratio stays above 200% in both scenarios.

## 2. Conclusions and recommendations

1. **Comfortable solvency** (210%), supported by high-quality Tier 1 capital (93% of eligible own funds).
2. **Health underwriting risk dominates** (58% of modules before diversification). Within it, premium and reserve risk on medical expenses weighs the most.
   - *Recommendation*: manage the group loss ratio (85%), the main lever.
   - Quota-share reinsurance on group health would be the most direct capital lever.
3. **Spread risk is the largest market risk** (EUR 10.5m).
   - *Recommendation*: shorten the duration of BBB corporate bonds, or replace them with EU government bonds, which are exempt from the spread shock.
4. **Disability annuities are long and sensitive to claim termination assumptions.** A 20% fall in recovery rates costs 3.5 ratio points.
   - *Recommendation*: build certified experience-based termination tables (the French BCAC tables are not open data; parametric tables are used here).
5. **2026 curve.** It is rebuilt from only 4 points, with a 6.8 bp gap on the published 30-year rate. A production run would use the full EIOPA file.

## 3. Charts

<p><img src="outputs/figures/e1CourbeEiopa.png" alt="Curve" width="49%"> <img src="outputs/figures/e2BestEstimate.png" alt="BE" width="49%"></p>
<p><img src="outputs/figures/e3ScrSouscription.png" alt="Underwriting SCR" width="49%"> <img src="outputs/figures/e4ScrMarcheEtAgregation.png" alt="Market SCR" width="49%"></p>
<p><img src="outputs/figures/e5BilanEtRatios.png" alt="Balance sheet" width="49%"> <img src="outputs/figures/e1TablesBiometriques.png" alt="Tables" width="49%"></p>

Chart labels are in French.

## 4. Code structure

```
solvabilite2-sante-prevoyance/
├── data/raw/                 EIOPA files (full 2021 file, 2023-2026 history), TH/TF tables, portfolios (sources: sourcesDonnees.md)
├── src/solvency2/
│   ├── config.py             assumptions and regulatory parameters
│   ├── marketData.py         step 1: Smith-Wilson, volatility adjustment, shocks, validation against 2021
│   ├── actuarialTables.py    step 1: mortality, disability termination
│   ├── portfolios.py         step 1: portfolios, assets, statutory balance sheet
│   ├── dataQuality.py        step 1: data checks and treatments
│   ├── bestEstimate.py       step 2: Chain Ladder / Mack, premium provision, annuities in payment, IBNR, reinsurance
│   ├── underwritingScr.py    step 3: health NSLT, SLT, catastrophe; life
│   ├── marketScr.py          step 4: market, counterparty, operational, BSCR, SCR, MCR, risk margin
│   ├── balanceSheet.py       step 5: balance sheet, own funds, tiering, sensitivities, QRT, ORSA
│   └── runAll.py             orchestrator
├── tests/  outputs/  docs/  presentation/
```

## 5. Running the project

```bash
pip install -e ".[dev]"
pytest -q
cd src && python -m solvency2.runAll
```

## 6. Limitations

- Portfolios and assets are generated, and termination tables are parametric.
- The equity symmetric adjustment is set to 0.
- Sensitivities are computed with a constant SCR.
- The ORSA relies on volume drivers.
- Parameters predate the Solvency II Directive review applicable from 2027.

Details are in the [actuarial function report](docs/validation/rapportValidation.md).
