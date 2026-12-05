import QuantLib as ql
import pytest
from src.pricer import price_bond, day_counter

EVAL = ql.Date(1, 1, 2024)

BASE = {
    "bond_id": "T1", "issue_date": "2021-02-08", "maturity_date": "2026-02-08",
    "coupon_rate": "0.03", "frequency": "Semiannual", "settlement_days": "3",
    "day_count": "Thirty360", "yield_rate": "0.04", "epsilon": "0.5",
    "demand_shock": "0.0",
}

def test_day_count_parity():
    dc = day_counter("Thirty360")
    d1 = ql.Date(1, 5, 2018)
    d2 = ql.Date(1, 8, 2018)
    assert abs(dc.yearFraction(d1, d2) - 0.25) < 1e-12

def test_zero_shock_equals_fair():
    fair, quoted = price_bond(BASE, EVAL)
    assert abs(fair - quoted) < 1e-10

def test_price_yield_monotonicity():
    prices = []
    for bump in [0.0, 0.0001, 0.001, 0.01]:
        row = dict(BASE)
        row["yield_rate"] = str(0.04 + bump)
        fair, _ = price_bond(row, EVAL)
        prices.append(fair)
    for a, b in zip(prices, prices[1:]):
        assert b < a
