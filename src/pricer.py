import csv
import time
import QuantLib as ql

def parse_date(s):
    y, m, d = map(int, s.split("-"))
    return ql.Date(d, m, y)

def day_counter(name):
    if name == "Thirty360":
        return ql.Thirty360(ql.Thirty360.BondBasis)
    if name == "ActualActual":
        return ql.ActualActual(ql.ActualActual.ISMA)
    raise ValueError(f"Unknown day count: {name}")

def frequency(name):
    return {"Annual": ql.Annual, "Semiannual": ql.Semiannual}[name]

def price_bond(row, eval_date):
    ql.Settings.instance().evaluationDate = eval_date
    issue = parse_date(row["issue_date"])
    maturity = parse_date(row["maturity_date"])
    coupon = float(row["coupon_rate"])
    freq = frequency(row["frequency"])
    settle_days = int(row["settlement_days"])
    dc = day_counter(row["day_count"])
    yld = float(row["yield_rate"])
    epsilon = float(row["epsilon"])
    shock = float(row["demand_shock"])

    schedule = ql.Schedule(
        issue, maturity, ql.Period(freq), ql.TARGET(),
        ql.Following, ql.Following, ql.DateGeneration.Backward, False
    )
    bond = ql.FixedRateBond(settle_days, 100.0, schedule, [coupon], dc)
    curve = ql.FlatForward(eval_date, yld, ql.Actual360())
    engine = ql.DiscountingBondEngine(ql.YieldTermStructureHandle(curve))
    bond.setPricingEngine(engine)

    fair = bond.cleanPrice()
    quoted = fair * (1 + epsilon * shock)
    return fair, quoted

def main():
    eval_date = ql.Date(1, 1, 2024)
    rows = []
    with open("data/bonds.csv") as f:
        rows = list(csv.DictReader(f))

    start = time.perf_counter()
    results = []
    for row in rows:
        fair, quoted = price_bond(row, eval_date)
        results.append((row["bond_id"], fair, quoted))
    elapsed = time.perf_counter() - start

    print(f"{'Bond':<8}{'Fair':>10}{'Quoted':>10}")
    for bid, fair, quoted in results:
        print(f"{bid:<8}{fair:>10.4f}{quoted:>10.4f}")
    print(f"\nPriced {len(results)} bonds in {elapsed:.4f}s "
          f"({len(results)/elapsed:.0f} bonds/sec)")

if __name__ == "__main__":
    main()