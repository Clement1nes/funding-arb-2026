"""Charts and summary statistics for the public report (README.md in this folder).

Descriptive market-structure analysis only.  Reads per-venue funding and price parquet files under data/
(pulled from the public endpoints listed in the README) and writes charts/*.png and stats.json.
Venue by venue, to stay light on memory.

    python make_charts.py
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE                       # expects a data/ folder next to this script
DIRS = [ROOT / "data" / "funding_free", ROOT / "data" / "funding_free_new"]
OUT = HERE / "charts"
VENUES = {"binance": "Binance", "kraken": "Kraken", "hyperliquid": "Hyperliquid", "tradexyz": "tradeXYZ",
          "lighter": "Lighter", "aster": "Aster", "grvt": "GRVT", "pacifica": "Pacifica", "extended": "Extended",
          "polymarket": "Polymarket", "entropy": "Entropy"}
MAJORS = {"BTC", "ETH", "SOL"}
TRADFI_EXTRA = set("PAXG XAUT XAU XAG XPT XPD COPPER NATGAS CL BZ SP500 NDX SPY QQQ".split())
Y0, Y1 = pd.Timestamp("2026-01-01"), pd.Timestamp("2026-11-30")
# print-style palette: navy, maroon, grey.  Series are also told apart by line style, so the exhibits survive
# black-and-white printing (the muted hues are a house-style choice, not a colour-only encoding).
BLUE, ORANGE, AQUA = "#1f3864", "#8c2d19", "#7f7f7f"
LS = {BLUE: "-", ORANGE: "--", AQUA: "-."}
RAMP = ["#e3e3e3", "#b0b0b0", "#6f86a6", "#1f3864"]
INK, INK2, GRID, AXIS = "#000000", "#333333", "#c8c8c8", "#000000"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "text.color": INK, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
                     "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.6,
                     "grid.linestyle": ":", "axes.axisbelow": True, "font.family": "serif",
                     "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 10.5, "lines.linewidth": 1.4,
                     "xtick.direction": "in", "ytick.direction": "in", "legend.frameon": False,
                     "savefig.dpi": 200, "figure.figsize": (7.4, 4.2)})
S = {}                                             # everything quoted in the README


def titled(ax, title, sub):
    """Exhibit titles and notes live in the report text, as captions; the figure itself carries none."""


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)


def long(v, sub=""):
    parts = [pd.read_parquet(d / sub / f"{v}.parquet") for d in DIRS if (d / sub / f"{v}.parquet").exists()]
    return pd.concat(parts).drop_duplicates(["ts", "symbol"])


def hourly_funding(v):
    """Hourly grid of per-hour funding (0 between settlements), NaN outside each symbol's first..last print."""
    w = long(v).pivot(index="ts", columns="symbol", values="rate")
    w = w.reindex(pd.date_range(w.index.min(), w.index.max(), freq="h"))
    return w.fillna(0.0).where(w.ffill().notna() & w.bfill().notna()).astype("float32")


def main():
    OUT.mkdir(exist_ok=True)
    weekly, monthly, btc, interval, ncov = {}, {}, {}, {}, {}
    for v in VENUES:
        f = long(v)
        interval[v] = float(f.groupby("symbol").ts.diff().dt.total_seconds().median() / 3600)
        h = hourly_funding(v)
        ncov[v] = int(h.shape[1])
        ann7 = h.rolling(168, min_periods=168).sum() * (8760 / 168)
        weekly[v] = ann7[(ann7.index.dayofweek == 0) & (ann7.index.hour == 0)]          # non-overlapping weeks
        monthly[v] = h.resample("MS").mean() * 8760
        if "BTC" in h:
            btc[v] = (h["BTC"].rolling(720, min_periods=720).sum() * (8760 / 720)).resample("D").last()
        del h, ann7
    tradfi = (set(weekly["tradexyz"].columns) | set(weekly["entropy"].columns) | TRADFI_EXTRA) - MAJORS
    cls = lambda s: "Major crypto-assets" if s in MAJORS else "Traditional assets" if s in tradfi else "Other crypto-assets"  # noqa: E731
    CL = ["Major crypto-assets", "Other crypto-assets", "Traditional assets"]
    CCOL = dict(zip(CL, (BLUE, ORANGE, AQUA)))
    S["venues"] = {VENUES[v]: {"symbols_in_study": ncov[v], "funding_interval_h": interval[v]} for v in VENUES}

    # 1. BTC funding by venue ---------------------------------------------------------------------------------
    B = pd.DataFrame(btc).loc["2025-10-01":] * 100
    fig, ax = plt.subplots()
    ax.fill_between(B.index, B.min(axis=1), B.max(axis=1), color="#dcdcdc", label="Range across venues", linewidth=0)
    ax.plot(B.index, B.median(axis=1), color=INK2, linewidth=1.0, linestyle=":", label="Median venue")
    for v, c in (("binance", BLUE), ("hyperliquid", ORANGE)):
        ax.plot(B.index, B[v], color=c, linestyle=LS[c], label=VENUES[v])
    ax.axhline(0, color=AXIS, linewidth=1)
    ax.set_ylabel("Annualised funding (%)")
    ax.legend(loc="upper right", ncol=2, fontsize=9)
    ax.margins(x=0.08)
    titled(ax, "The same Bitcoin perp pays different funding on every venue",
           "BTC perpetual, trailing 30-day funding annualised. Positive = longs pay shorts.")
    save(fig, "01_btc_funding_by_venue")
    b26 = B.loc[Y0:Y1]
    S["btc"] = {"mean_2026_by_venue": {VENUES[v]: round(float(b26[v].mean()), 2) for v in b26 if b26[v].notna().sum() > 60},
                "avg_cross_venue_range_2026": round(float((b26.max(axis=1) - b26.min(axis=1)).mean()), 2),
                "max_cross_venue_range_2026": round(float((b26.max(axis=1) - b26.min(axis=1)).max()), 2)}

    # 2. funding level by asset class ----------------------------------------------------------------------------
    rows = []
    for v in VENUES:
        m = monthly[v].loc["2025-09-01":"2026-11-01"]
        for s in m:
            rows.append(pd.DataFrame({"month": m.index, "cls": cls(s), "f": m[s].to_numpy() * 100}))
    M = pd.concat(rows).dropna()
    q = M.groupby(["month", "cls"]).f.quantile([0.25, 0.5, 0.75]).unstack()
    fig, ax = plt.subplots()
    for c in CL:
        x = q.xs(c, level="cls")
        ax.fill_between(x.index, x[0.25], x[0.75], color=CCOL[c], alpha=0.10, linewidth=0)
        ax.plot(x.index, x[0.5], color=CCOL[c], linestyle=LS[CCOL[c]], label=c, marker="o", markersize=3)
    ax.axhline(0, color=AXIS, linewidth=1)
    ax.set_ylabel("Annualised funding (%)")
    ax.legend(loc="upper right", fontsize=9)
    titled(ax, "Similar typical funding across asset classes, very different spread",
           "Median monthly funding across all listed markets in each group, annualised; band = middle 50% of markets.")
    save(fig, "02_funding_by_asset_class")
    m26 = M[(M.month >= Y0) & (M.month <= Y1)]
    S["class_levels_2026"] = {c: {k: round(float(val), 2) for k, val in
                                 m26[m26.cls == c].f.quantile([0.1, 0.25, 0.5, 0.75, 0.9]).items()} for c in CL}
    S["class_share_negative_2026"] = {c: round(float((m26[m26.cls == c].f < 0).mean()), 3) for c in CL}

    # 3 + 4 + 5. cross-venue gaps: size, who is expensive, persistence -------------------------------------------
    syms = sorted(set().union(*[set(w.columns) for w in weekly.values()]))
    gaps, dev, pers = {c: [] for c in CL}, [], {t: [[] for _ in range(9)] for t in (10, 20, 50)}
    for s in syms:
        cols = {v: weekly[v][s] for v in VENUES if s in weekly[v]}
        if len(cols) < 2:
            continue
        X = pd.DataFrame(cols) * 100
        x26 = X.loc[Y0:Y1]
        for a, b in combinations(X.columns, 2):
            g = (X[a] - X[b])
            g26 = g.loc[Y0:Y1].dropna()
            gaps[cls(s)].append(g26.abs().to_numpy())
            arr = g.to_numpy()
            for thr in pers:
                for i in np.flatnonzero((np.abs(arr) > thr) & (g.index >= Y0) & (g.index <= Y1)):
                    for k in range(9):
                        if i + k < len(arr) and np.isfinite(arr[i + k]):
                            pers[thr][k].append(np.sign(arr[i]) * arr[i + k])
        ok = x26[x26.notna().sum(axis=1) >= 3]
        for v in ok.columns:                                      # each venue against the median of the others
            d = (ok[v] - ok.drop(columns=v).median(axis=1)).dropna()
            dev.append(pd.DataFrame({"venue": v, "dev": d.to_numpy(), "cls": cls(s)}))
    G = {c: np.concatenate(gaps[c]) for c in CL}
    thr = (5, 10, 20, 50)
    share = {c: [float((G[c] > t).mean()) * 100 for t in thr] for c in CL}
    fig, ax = plt.subplots()
    xpos, wdt = np.arange(len(thr)), 0.26
    for i, c in enumerate(CL):
        bars = ax.bar(xpos + (i - 1) * wdt, share[c], wdt * 0.9, color=CCOL[c], label=c, edgecolor="black", linewidth=0.5)
        for r, val in zip(bars, share[c]):
            ax.text(r.get_x() + r.get_width() / 2, val + 1, f"{val:.0f}%", ha="center", fontsize=8.5, color=INK)
    ax.set_xticks(xpos, [f"Above {t}% p.a." for t in thr])
    ax.set_ylabel("Share of venue-pair weeks (%)")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper right", fontsize=9)
    titled(ax, "Large cross-venue funding gaps are routine outside the majors",
           "Absolute 7-day funding difference (annualised) between two venues listing the same perp; weekly, 2026.")
    save(fig, "03_gap_distribution")
    S["gaps_2026"] = {c: {"pair_weeks": int(len(G[c])), "median": round(float(np.median(G[c])), 2),
                          "p75": round(float(np.quantile(G[c], 0.75)), 2), "p90": round(float(np.quantile(G[c], 0.9)), 2),
                          **{f"share_above_{t}": round(sh, 1) for t, sh in zip(thr, share[c])}} for c in CL}

    D = pd.concat(dev)
    D = D[D.cls != "Major crypto-assets"]
    piv = D.groupby(["venue", "cls"]).dev.median().unstack()
    cnt = D.groupby(["venue", "cls"]).dev.size().unstack()
    piv = piv.where(cnt >= 200).dropna(how="all").sort_values("Other crypto-assets", na_position="first")
    fig, ax = plt.subplots(figsize=(9, 5.2))
    y = np.arange(len(piv))
    for i, c in enumerate(("Other crypto-assets", "Traditional assets")):
        ax.barh(y + (0.5 - i) * 0.36, piv[c], 0.32, color=CCOL[c], label=c, edgecolor="black", linewidth=0.5)
        for yy, val in zip(y + (0.5 - i) * 0.36, piv[c]):
            if np.isfinite(val):
                ax.text(val + (0.15 if val >= 0 else -0.15), yy, f"{val:+.1f}", va="center",
                        ha="left" if val >= 0 else "right", fontsize=8.5, color=INK)
    ax.axvline(0, color=AXIS, linewidth=1)
    ax.set_yticks(y, [VENUES[v] for v in piv.index])
    ax.set_xlabel("Median difference, percentage points per year")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", fontsize=9)
    ax.margins(x=0.12)
    titled(ax, "Some venues are structurally expensive to be long on",
           "Venue funding minus the median of the other venues listing the same perp (7-day, 2026). Right = longs pay more.")
    save(fig, "04_venue_premium")
    S["venue_premium_2026"] = {VENUES[v]: {c: (None if not np.isfinite(piv.loc[v, c]) else round(float(piv.loc[v, c]), 2))
                                           for c in ("Other crypto-assets", "Traditional assets")} for v in piv.index}

    fig, ax = plt.subplots()
    S["persistence_2026"] = {}
    for t, c in zip((10, 20, 50), (BLUE, ORANGE, AQUA)):
        mean = np.array([np.mean(x) for x in pers[t]])
        same = [float(np.mean(np.array(x) > 0)) for x in pers[t]]
        ax.plot(range(9), mean / mean[0] * 100, color=c, linestyle=LS[c], marker="o", markersize=3,
                label=f"Gap above {t}% p.a. at week 0")
        S["persistence_2026"][f"above_{t}"] = {"episodes": len(pers[t][0]), "mean_gap_week0": round(float(mean[0]), 1),
                                               "remaining_pct_by_week": [round(float(x), 1) for x in mean / mean[0] * 100],
                                               "same_sign_share_by_week": [round(x, 3) for x in same]}
    ax.axhline(0, color=AXIS, linewidth=1)
    ax.set_xlabel("Weeks after initial observation")
    ax.set_ylabel("Share of initial differential remaining (%)")
    ax.set_ylim(bottom=min(0, ax.get_ylim()[0]))
    ax.legend(loc="upper right", fontsize=9)
    ax.margins(x=0.08)
    titled(ax, "Most of a gap is gone within a week, but a tail lasts for months",
           "Average funding gap in later non-overlapping weeks, in the direction of the original gap. Venue pairs, 2026.")
    save(fig, "05_gap_persistence")

    # 6. break-even holding period (pure arithmetic) -----------------------------------------------------------
    gap = np.linspace(5, 100, 200)
    fig, ax = plt.subplots()
    for cost, c, lab in ((6, AQUA, "6 bp round trip"),
                         (20, BLUE, "20 bp round trip"),
                         (40, ORANGE, "40 bp round trip")):
        d = cost / 1e4 / (gap / 100 / 365)
        ax.plot(gap, d, color=c, linestyle=LS[c], label=lab)
        ax.annotate(f"{cost} bp", (gap[18], d[18]), xytext=(0, 7), textcoords="offset points", color=INK, fontsize=9)
    ax.set_yscale("log")
    ax.set_yticks([1, 2, 5, 10, 20, 50, 100], ["1", "2", "5", "10", "20", "50", "100"])
    ax.set_xlabel("Funding differential between the two venues (% p.a.)")
    ax.set_ylabel("Days to recover round-trip cost (log scale)")
    ax.legend(loc="upper right", fontsize=9)
    titled(ax, "Costs set a minimum holding period",
           "Days of funding needed to cover opening and closing both legs (four fills), if the gap holds at that level.")
    save(fig, "06_breakeven_days")
    S["breakeven_days"] = {f"{c}bp": {f"{g}%": round(c / 1e4 / (g / 100 / 365), 1) for g in (10, 20, 50)} for c in (6, 20, 40)}

    # 7 + 8. liquidity of listings and tail moves (price files, one venue at a time) -----------------------------
    buckets = [r"Under \$0.1M", r"\$0.1M to \$0.5M", r"\$0.5M to \$5M", r"Over \$5M"]
    liq, best = {}, {}
    for v in VENUES:
        p = long(v, "px")
        end = p.ts.max()
        adv = p[p.ts > end - pd.Timedelta(days=30)].groupby("symbol").qvol.sum() / 30
        if v not in ("hyperliquid", "tradexyz", "entropy"):       # their long tail was not downloaded (see README)
            liq[v] = pd.cut(adv, [-1, 1e5, 5e5, 5e6, np.inf], labels=buckets).value_counts().reindex(buckets)
        tot = p.groupby("symbol").qvol.sum()
        for s, val in tot.items():
            if val > best.get(s, (0, None))[0]:
                best[s] = (val, v)
        del p
    L = pd.DataFrame(liq).T
    L = L.loc[L.sum(axis=1).sort_values().index]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    left = np.zeros(len(L))
    for b, c in zip(buckets, RAMP):
        ax.barh([VENUES[v] for v in L.index], L[b], left=left, color=c, label=b, edgecolor="black", linewidth=0.5)
        left += L[b].to_numpy()
    for i, v in enumerate(L.index):
        ax.text(left[i] + 3, i, f"{int(L.loc[v, buckets[2:]].sum())} of {int(left[i])} above \$0.5M",
                va="center", fontsize=8.5, color=INK)
    ax.set_xlabel("Number of cross-listed contracts")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", fontsize=9, title="Average daily volume")
    ax.margins(x=0.25)
    titled(ax, "Most listed perps barely trade",
           "Perps listed on two or more venues, by 30-day average daily volume (November 2026).")
    save(fig, "07_liquidity_of_listings")
    S["liquidity_nov_2026"] = {VENUES[v]: {"listed": int(L.loc[v].sum()), "over_0.5M": int(L.loc[v, buckets[2:]].sum()),
                                           "over_5M": int(L.loc[v, buckets[3]])} for v in L.index}

    worst = {c: [] for c in CL}
    byv = {}
    for s, (_, v) in best.items():
        byv.setdefault(v, []).append(s)
    events = []
    for v, ss in byv.items():
        p = long(v, "px")
        p = p[p.symbol.isin(ss)].pivot(index="ts", columns="symbol", values="close")
        sr = p.pct_change(fill_method=None)
        nxt = (p.shift(-2) / p - 1)                               # what the next two hours did
        tick = (np.sign(nxt) != np.sign(sr)) & (nxt.abs() > 0.5 * sr.abs())
        r = sr.abs().where(~tick & (sr.abs() <= 0.6))             # bad ticks reverse; above 60% is a split or relisting
        for s in r:
            x = r[s].dropna()
            if len(x) > 24 * 60:
                worst[cls(s)].append(float(x.max()) * 100)
                events.append((float(x.max()) * 100, s, VENUES[v], str(x.idxmax())[:13]))
        del p, r
    fig, ax = plt.subplots()
    grid = np.linspace(0, 60, 121)
    S["tail_moves"] = {}
    for c in CL:
        w = np.array(worst[c])
        ax.plot(grid, [(w > g).mean() * 100 for g in grid], color=CCOL[c], linestyle=LS[CCOL[c]],
                label=f"{c} ({len(w)} contracts)")
        S["tail_moves"][c] = {"perps": int(len(w)), "median_worst_hour": round(float(np.median(w)), 1),
                              "share_worst_over_10": round(float((w > 10).mean()) * 100, 1),
                              "share_worst_over_20": round(float((w > 20).mean()) * 100, 1),
                              "share_worst_over_33": round(float((w > 33).mean()) * 100, 1)}
    for lev, xv in (("5x", 20), ("3x", 33.3), ("2x", 50)):
        ax.axvline(xv, color=AXIS, linewidth=1, linestyle=(0, (4, 3)))
        ax.text(xv - 0.6, 96, f"{lev} margin exhausted", color=INK2, fontsize=8.5, va="top", ha="right")
    ax.set_xlabel("Largest hourly price move in the sample (%)")
    ax.set_ylabel("Share of contracts exceeding (%)")
    ax.set_xlim(0, 60)
    ax.set_ylim(0, 100)
    ax.legend(loc="center right", fontsize=9)
    titled(ax, "Leverage is capped by the worst hour, not the average one",
           "Largest one-hour move per perp on its most liquid venue, Aug 2025 to Nov 2026; bad ticks and splits excluded.")
    save(fig, "08_worst_hour_by_class")
    S["tail_moves"]["largest"] = [dict(zip(("move_pct", "symbol", "venue", "hour_utc"), (round(e[0], 1), *e[1:])))
                                  for e in sorted(events, reverse=True)[:8]]

    # 9. the classic single-venue carry, long history -----------------------------------------------------------
    t = pd.read_parquet(ROOT / "data" / "tardis" / "panels" / "bnf_funding_events.parquet", columns=["BTCUSDT", "ETHUSDT"])
    t = t.rename(columns=lambda c: c[:-4]).loc[:"2025-07-31"]
    f = long("binance")
    f = f[f.symbol.isin(["BTC", "ETH"])].pivot(index="ts", columns="symbol", values="rate")
    H = pd.concat([t, f]).fillna(0.0)
    yr = (H.groupby(H.index.year).sum() / (H.groupby(H.index.year).apply(lambda x: (x.index.max() - x.index.min()).days + 1)
                                           .to_numpy()[:, None]) * 365 * 100).loc[2020:2026]
    fig, ax = plt.subplots()
    xs = np.arange(len(yr))
    for i, (s, c) in enumerate((("BTC", BLUE), ("ETH", ORANGE))):
        bars = ax.bar(xs + (i - 0.5) * 0.38, yr[s], 0.34, color=c, label=f"{s} perpetual", edgecolor="black", linewidth=0.5)
        for r, val in zip(bars, yr[s]):
            ax.text(r.get_x() + r.get_width() / 2, val + 0.4, f"{val:.1f}", ha="center", fontsize=8.5, color=INK)
    ax.axhline(4, color=INK2, linewidth=1, linestyle=(0, (4, 3)), label="4% (roughly a T-bill)")
    ax.axhline(0, color=AXIS, linewidth=1)
    ax.set_xticks(xs, [f"{y}" if y < 2026 else "2026\n(to Nov)" for y in yr.index])
    ax.set_ylabel("Funding received by a short position (% p.a.)")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper right", fontsize=9)
    titled(ax, "The classic single-venue carry has faded to roughly cash returns",
           "Binance USDT-margined BTC and ETH perpetuals: settled funding per calendar year, annualised, before any costs.")
    save(fig, "09_binance_carry_history")
    S["binance_yearly"] = {int(y): {s: round(float(yr.loc[y, s]), 2) for s in ("BTC", "ETH")} for y in yr.index}

    (HERE / "stats.json").write_text(json.dumps(S, indent=1))
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
