"""Zomato at IPO (July 2021): bridge from our v2 framework value to
Damodaran's published value, one input at a time.

Base-year data: Zomato prospectus (FY2021, INR million), as reproduced in
Damodaran's ZomatoIPO.xlsx. Damodaran's story inputs come from the same file
and are used ONLY in this comparison, never in our framework value.
"""
import numpy as np

RF, ERP_MATURE = 0.0425, 0.0472
REV0, EBIT0 = 19937.89, -4804.56
CASH, IPO_CASH, NONOP, DEBT, MINORITY = 15332.03, 90000.0, 30627.67, 1534.63, 57.09
YEARS = np.arange(1, 11)


def dcf(rev, margin, tax, s2c, wacc, wacc_T, roic_T, lag_next=True, nol=False,
        p_fail=0.0, fail_frac=0.5, options=0.0, shares=7845.2):
    rev11 = rev[-1] * (1 + RF)
    ebit = rev * margin
    if nol:  # carry losses forward (Damodaran)
        nopat, bank = np.zeros(10), 0.0
        for i in range(10):
            if ebit[i] <= 0:
                nopat[i], bank = ebit[i], bank - ebit[i]
            else:
                taxable = max(ebit[i] - bank, 0.0)
                bank = max(bank - ebit[i], 0.0)
                nopat[i] = ebit[i] - taxable * tax[i]
    else:
        nopat = np.where(ebit > 0, ebit * (1 - tax), ebit)
    if lag_next:  # our engine: reinvest for next year's growth
        nxt = np.append(rev[1:], rev11)
        reinv = (nxt - rev) / s2c
    else:         # Damodaran's sheet: reinvest for this year's growth
        prev = np.insert(rev[:-1], 0, REV0)
        reinv = (rev - prev) / s2c
    fcff = nopat - reinv
    disc = np.cumprod(1 / (1 + wacc))
    nopat11 = rev11 * margin[-1] * (1 - tax[-1])
    tv = nopat11 * (1 - RF / roic_T) / (wacc_T - RF)
    op = (fcff * disc).sum() + tv * disc[-1]
    op = op * (1 - p_fail) + p_fail * fail_frac * op
    eq = op - DEBT - MINORITY + CASH + IPO_CASH + NONOP - options
    return eq / shares


def ours():
    g = 0.43 * 0.25 + 0.57 * 0.034           # median hist growth capped 25%, shrunk
    gr = np.array([g if t <= 5 else g + (RF - g) * (t - 5) / 5 for t in YEARS])
    m0, mT = EBIT0 / REV0, 0.0602            # loss-maker -> global restaurant margin
    k0 = RF + 0.906 * 0.0665
    wT = RF + ERP_MATURE
    return dict(rev=REV0 * np.cumprod(1 + gr),
                margin=np.array([m0 + (mT - m0) * min(t / 5, 1) for t in YEARS]),
                tax=np.full(10, 0.25),
                s2c=np.full(10, max(1.459, wT / (mT * 0.75))),
                wacc=np.array([k0 if t <= 5 else k0 + (wT - k0) * (t - 5) / 5 for t in YEARS]),
                wacc_T=wT, roic_T=wT)


# Damodaran's inputs (ZomatoIPO.xlsx, Valuation output sheet)
D_REV = np.array([30974.78, 39852.91, 51270.19, 65951.07, 84826.17, 105905.47,
                  126768.85, 145213.72, 158863.81, 165615.52])
D_MARGIN = np.array([-0.10, 0.0125, 0.06875, 0.125, 0.18125, 0.20226, 0.2725 * 0 + 0.24325,
                     0.28425, 0.31525, 0.35])
D_S2C = np.array([5, 2.5, 2.5, 2.5, 2.5, 3, 3, 3, 3, 3], float)
D_WACC = np.array([0.102525] * 5 + [0.10252517 + (0.0897 - 0.10252517) * k / 5 for k in range(1, 6)])

if __name__ == "__main__":
    # margins yrs 7-10: back out from his EBIT(1-t) rows to avoid transcription error
    d_ebit_7_10 = np.array([24503.10, 35577.36, 38921.63, 40575.80]) / 0.7
    D_MARGIN[6:] = d_ebit_7_10 / D_REV[6:]
    steps = [
        ("Our v2 framework", {}),
        ("+ his revenue path (TAM x 40% share)", dict(rev=D_REV)),
        ("+ his margin path (-10% -> 35%)", dict(margin=D_MARGIN)),
        ("+ his sales-to-capital (5 / 2.5 / 3)", dict(s2c=D_S2C)),
        ("+ his terminal ROIC 12%", dict(roic_T=0.12)),
        ("+ his tax 30% with loss carry-forward", dict(tax=np.full(10, 0.30), nol=True)),
        ("+ his cost of capital 10.25%", dict(wacc=D_WACC)),
        ("+ his reinvestment timing", dict(lag_next=False)),
        ("+ his 10% failure probability", dict(p_fail=0.10)),
        ("+ his options & share count", dict(options=73244.53, shares=7946.68)),
    ]
    cur = ours()
    prev = None
    print(f"{'Step':45s} {'Rs/share':>9s} {'change':>8s}")
    for name, chg in steps:
        cur.update(chg)
        v = dcf(**cur)
        print(f"{name:45s} {v:9.1f} {'' if prev is None else f'{v - prev:+8.1f}'}")
        prev = v
    print("Damodaran's published value: 40.8/share; IPO price 76")
    # one-at-a-time from our base
    print("\nOne at a time (each of his inputs alone, rest ours):")
    base = dcf(**ours())
    for name, chg in steps[1:]:
        c = ours(); c.update(chg)
        print(f"{name[2:]:43s} {dcf(**c) - base:+8.1f}")
