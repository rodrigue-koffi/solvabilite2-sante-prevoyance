"""Tests unitaires Solvabilité II : formules de la formule standard et propriétés des courbes."""

import numpy as np
import pytest
from solvency2 import marketData, marketScr, bestEstimate, utils
from solvency2 import config as C


def testSmithWilsonReproducesLiquidPoints():
    mats, rates = [1, 2, 5, 10, 20], [0.025, 0.026, 0.027, 0.029, 0.030]
    r, alpha = marketData.smithWilson(mats, rates, out=np.array(mats, float))
    assert np.allclose(r, rates, atol=1e-10)


def testSpreadFactorRegulatoryValues():
    # Règlement délégué 2015/35 art. 176 : CQS 0, duration 5 → 0,9 % × 5 = 4,5 % ; CQS 3, duration 10 → 12,5 % + 1,5 % × 5
    assert marketScr.spreadFactor(5, 0) == pytest.approx(0.045)
    assert marketScr.spreadFactor(10, 3) == pytest.approx(0.20)


def testSpreadFactorMonotone():
    for cqs in range(5):
        f = [marketScr.spreadFactor(d, cqs) for d in np.linspace(0.5, 30, 60)]
        assert np.all(np.diff(f) >= 0) and max(f) <= 1.0


def testCounterpartyDefaultAdjustmentPositive():
    assert bestEstimate.counterpartyDefaultAdjustment(1e6, 0.002) > 0


def testScrAggregationDiversifies():
    m = np.array([[1, 0.25], [0.25, 1]])
    assert utils.aggregate([10.0, 10.0], m) < 20.0


def testTaxRate():
    assert C.taxRate == pytest.approx(0.2583)
