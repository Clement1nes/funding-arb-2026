# Perp funding arbitrage in 2026: what the data says

A descriptive study of perpetual-futures funding across eleven venues, from August 2025 to November 2026.
It covers how funding differs between venues for the same contract, how long those differences last, what
they cost to capture, and where the data will mislead you. It does not describe or evaluate any trading
strategy.

## Key findings

1. **The classic single-venue carry is close to cash.** Being short the Binance BTC perp earned 3.4% a year in
   funding in 2026 (to November) and 5.1% in 2025, down from 11.9% in 2024 and 30.6% in 2021. ETH earned 2.2%.
2. **The same contract pays different funding on every venue.** For BTC alone, the gap between the highest and
   lowest of nine venues averaged 4.9 percentage points a year in 2026 and reached 10.4.
3. **Outside the majors, large gaps are routine.** For altcoins, 36% of venue-pair weeks had a funding gap above
   10% a year and 17% above 20%. For TradFi perps (stocks, commodities, indices) the figures are 31% and 15%.
   For BTC, ETH and SOL they are 5% and 0.4%.
4. **Gaps decay quickly but not fully.** A gap above 20% a year is on average 43% of its size a week later, 18%
   after a month and 8% after two months. It still has the same sign 79% of the time after one week and 59%
   after eight.
5. **Costs set a minimum holding period.** At a 20 bp round-trip cost, a 10% gap needs about a week to pay for
   itself and a 20% gap about 3.6 days, assuming the gap holds.
6. **Most listed perps barely trade.** On the decentralised venues, between 16% and 42% of cross-listed perps
   traded more than $0.5M a day in November 2026. On Kraken it was 46% and on Binance 332 of 336.
7. **Leverage is limited by the worst hour.** 61% of altcoin perps had at least one hour with a move above 20%,
   and 24% had one above 33%. For TradFi perps the figures are 8% and 1%.
8. **Raw exchange data contains traps** that produce fake funding income if not handled: delisted markets that
   keep printing funding, stock splits recorded at different hours on different venues, and tickers that mean
   different assets on different venues.

## Scope and data

| | |
|---|---|
| Period | 1 August 2025 to 30 November 2026. Figures labelled "2026" use 1 January to 30 November 2026. |
| Venues | Binance, Kraken Futures, Hyperliquid, tradeXYZ, Entropy, Lighter, Aster, GRVT, Pacifica, Extended, Polymarket |
| Markets | About 360 perps listed on two or more venues |
| Data | Settled funding and hourly candles (last trade and dollar volume) from each venue's free public API |
| Asset groups | Majors (BTC, ETH, SOL); TradFi perps (anything listed on the TradFi-only venues tradeXYZ or Entropy, plus gold, silver, platinum, palladium, copper, oil, gas and index products); altcoins (everything else) |

Funding is always quoted annualised, and positive means longs pay shorts. A "gap" is the difference in 7-day
funding between two venues listing the same perp. tradeXYZ and Entropy are separate markets that run on
Hyperliquid's infrastructure.

| Venue | Perps in this study | Usual funding interval | Indicative taker fee |
|---|---|---|---|
| Binance | 336 | 4h or 8h, varies by market | 0.050% (base tier) |
| Aster | 334 | 1h to 8h, varies by market | 0.040% |
| Extended | 256 | 1h | 0.025% |
| Lighter | 199 | 1h | 0% |
| GRVT | 178 | 4h or 8h | 0.045% |
| Kraken Futures | 144 | 1h | 0.050% (base tier) |
| Polymarket | 91 | 1h | 0.040% |
| tradeXYZ | 81 | 1h | 0.009% |
| Pacifica | 79 | 1h | 0.040% |
| Hyperliquid | 71 | 1h | 0.045% |
| Entropy | 12 | 1h | 0.009% |

Fees are taken from a public fee tracker on 30 November 2026 and from base-tier exchange schedules. Check each
venue before relying on them.

## 1. The classic carry has faded

![Binance BTC and ETH funding by year](charts/09_binance_carry_history.png)

Shorting a perp against spot on one exchange was the original funding trade. On Binance it paid 17% to 38% a
year in 2020 and 2021. It has paid about cash since 2025, before fees, borrowing costs and exchange risk.

| Year | BTC | ETH |
|---|---|---|
| 2020 | 17.2% | 27.4% |
| 2021 | 30.6% | 37.6% |
| 2022 | 4.2% | 0.8% |
| 2023 | 7.9% | 8.3% |
| 2024 | 11.9% | 13.0% |
| 2025 | 5.1% | 4.9% |
| 2026 (to November) | 3.4% | 2.2% |

The interesting question in 2026 is therefore not the level of funding on one venue but the difference
between venues.

## 2. One asset, many funding rates

![BTC funding by venue](charts/01_btc_funding_by_venue.png)

Even for Bitcoin, the most arbitraged contract in the market, venues disagree persistently. Average 2026
funding on the BTC perp:

| Venue | Average 2026 BTC funding |
|---|---|
| Binance | 3.4% |
| Kraken Futures | 3.6% |
| Aster | 3.8% |
| Lighter | 4.7% |
| GRVT | 5.3% |
| Pacifica | 5.3% |
| Hyperliquid | 5.7% |
| Extended | 6.3% |
| Polymarket | 8.1% |

The two centralised exchanges sit at the bottom and the decentralised venues above them. The spread between
the highest and lowest venue averaged 4.9 points and peaked at 10.4. Polymarket's perp data starts in May
2026, so its figure covers a shorter window.

## 3. Similar typical funding, very different spread

![Funding by asset class](charts/02_funding_by_asset_class.png)

The typical market in each group paid a similar rate in 2026, a median of 4.6% for majors, 5.5% for altcoins
and 6.0% for TradFi perps. What differs is the spread around that median:

| Group | 10th percentile | Median | 90th percentile | Share of market-months with negative funding |
|---|---|---|---|---|
| Majors | −2.8% | 4.6% | 8.7% | 23% |
| Altcoins | −24.3% | 5.5% | 21.0% | 31% |
| TradFi perps | −4.1% | 6.0% | 23.0% | 16% |

Altcoin funding is two-sided: a tenth of market-months paid shorts more than 24% a year, and another tenth
charged longs more than 21%. TradFi perps are skewed to the positive side. The TradFi band in the chart is
jumpy in late 2025 because few such markets existed then.

## 4. How big are cross-venue gaps?

![Distribution of cross-venue gaps](charts/03_gap_distribution.png)

| Group | Venue-pair weeks | Median gap | 90th percentile | Above 10% | Above 20% | Above 50% |
|---|---|---|---|---|---|---|
| Majors | 4,640 | 2.9% | 7.8% | 4.9% | 0.4% | 0.0% |
| Altcoins | 92,985 | 6.3% | 28.2% | 35.8% | 16.7% | 4.2% |
| TradFi perps | 34,112 | 5.6% | 27.7% | 30.7% | 14.8% | 4.2% |

Each observation is one perp on one pair of venues in one week of 2026. A gap above 20% a year between two
venues listing the same altcoin or the same stock perp is not a rare event; it is about one observation in six.

## 5. Which venues run rich or cheap?

![Venue funding premium](charts/04_venue_premium.png)

For each perp listed on three or more venues, this compares one venue's funding with the median of the
others. Positive means longs pay more there than elsewhere.

| Venue | Altcoins | TradFi perps |
|---|---|---|
| Pacifica | +1.9 | +2.6 |
| Lighter | +1.7 | +0.2 |
| Hyperliquid | +0.9 | n/a |
| Aster | +0.5 | −3.5 |
| GRVT | +0.4 | +0.3 |
| Extended | +0.3 | 0.0 |
| Binance | −0.9 | −1.3 |
| Polymarket | −5.6 | +2.9 |
| Kraken Futures | −8.2 | +8.3 |
| tradeXYZ | n/a | +2.3 |

Most venues sit within two points of the pack. The outliers are the newest books: Kraken's altcoin perps
fund well below the other venues and its TradFi perps well above, and Polymarket shows the same pattern
at smaller size. Two cautions: Kraken's public history covers one year, and its stock perps are written on
tokenised shares, which may not behave like the index-priced stock perps elsewhere.

## 6. How long do gaps last?

![Gap persistence](charts/05_gap_persistence.png)

Take every venue-pair week in 2026 where the gap exceeded a threshold, then follow the same pair through the
next eight non-overlapping weeks.

| Starting gap | Episodes | Average size at week 0 | Left after 1 week | After 4 weeks | After 8 weeks | Same sign after 1 / 4 / 8 weeks |
|---|---|---|---|---|---|---|
| Above 10% | 44,018 | 32% | 48% | 22% | 12% | 80% / 68% / 62% |
| Above 20% | 20,566 | 53% | 43% | 18% | 8% | 79% / 65% / 59% |
| Above 50% | 5,319 | 119% | 37% | 13% | 4% | 76% / 61% / 54% |

Two things are true at once. More than half of a gap is gone within a week, and larger gaps decay faster.
But the direction is sticky: four in five gaps still point the same way a week later, and roughly three in
five two months later. Part of the first-week drop is mechanical, since selecting on an extreme reading
guarantees some reversion.

## 7. What it costs to harvest a gap

![Break-even holding period](charts/06_breakeven_days.png)

Capturing a gap means four fills: open and close on each of two venues. The days of funding needed to cover
that round trip, if the gap holds at its starting level:

| Round-trip cost | 10% gap | 20% gap | 50% gap |
|---|---|---|---|
| 6 bp (zero-fee venues, tight books) | 2.2 days | 1.1 days | 0.4 days |
| 20 bp (typical decentralised pair, taker) | 7.3 days | 3.6 days | 1.5 days |
| 40 bp (thin TradFi perps, taker) | 14.6 days | 7.3 days | 2.9 days |

Read this together with section 6. Because a gap loses more than half its size in the first week, the true
break-even is longer than these figures. A 10% gap at 20 bp is unlikely to pay for itself at all; fee level
and patience matter more than the size of the headline gap.

## 8. Listed is not the same as tradable

![Liquidity of listings](charts/07_liquidity_of_listings.png)

| Venue | Cross-listed perps | Over $0.5M a day | Over $5M a day |
|---|---|---|---|
| Binance | 336 | 332 | 215 |
| Aster | 334 | 53 | 12 |
| Extended | 256 | 54 | 6 |
| Lighter | 191 | 69 | 30 |
| GRVT | 178 | 69 | 8 |
| Kraken Futures | 144 | 66 | 8 |
| Polymarket | 91 | 38 | 4 |
| Pacifica | 75 | 12 | 5 |

Average daily volume over the last 30 days of November 2026. Funding rates are published for every listed
market whether or not anyone trades it, and the largest gaps tend to appear on the thinnest books. A funding
gap on a market trading $50k a day is a number, not an opportunity. Hyperliquid, tradeXYZ and Entropy are left
out of this table because only their markets above $0.5M a day were collected.

## 9. Tail risk caps leverage

![Worst hour by asset class](charts/08_worst_hour_by_class.png)

A hedged position has two legs on two venues, each with its own margin. A gain on one venue does not top up
the other in time, so the binding risk is how far one leg can move before margin can be shifted.

| Group | Perps | Median worst hour | Worst hour above 10% | Above 20% | Above 33% |
|---|---|---|---|---|---|
| Majors | 3 | 6.4% | 0% | 0% | 0% |
| Altcoins | 265 | 24.2% | 83% | 61% | 24% |
| TradFi perps | 84 | 9.5% | 45% | 8% | 1% |

A 20% hourly move exhausts the margin of a 5x position and a 33% move that of a 3x position. Three in five
altcoin perps had at least one hour that would have wiped out 5x margin on one leg. The sample includes the
10 October 2025 liquidation cascade. These are hourly closes, so moves inside the hour were larger.

## 10. Data pitfalls

Every one of these appeared in the raw data and each produces fictitious funding income if ignored.

- **Delisted markets keep printing.** Several venues go on publishing a funding rate, and sometimes flat
  candles, for months after a market stops trading. One venue listed both a live crude-oil perp and a
  delisted one under near-identical names: the dead market showed a constant +3.5% a year while the live one
  averaged about −27%. Filter on market status, and treat a market with no trades in 24 hours as gone.
- **Splits and unit changes land at different hours.** One stock's 8-for-1 split was applied six hours apart
  on two venues, which looks like an 87% move in one leg and then the other.
- **Same ticker, different asset.** A handful of tickers refer to unrelated tokens on different venues. Check
  that the price ratio between two venues is stable before treating them as one contract.
- **Scaled contracts.** The same token appears as `PEPE`, `kPEPE` and `1000PEPE`. Returns and funding rates
  are unaffected by the scale, but prices are not comparable directly.
- **Bad ticks.** Single-venue prints of −50% that reverse within an hour or two occur even on large markets.
- **Flat candles are not prices.** Many venues emit a candle every hour with zero volume. A last-trade price
  from an empty hour is not a level you could have dealt at.
- **Funding intervals vary and change.** Intervals of 1, 4 and 8 hours coexist, sometimes on one venue, and
  individual markets switch. Sum settled payments over time; never assume 8 hours.
- **Units differ.** Rates arrive as fractions on most venues, as percentages on GRVT and Lighter, and on
  Lighter as an unsigned number with a separate field naming the paying side.
- **History is shallow in places.** Hyperliquid serves only the latest 5,000 candles per market, Kraken about
  one year of funding, and GRVT's settled funding starts in October 2025.

## Data sources

All endpoints are public and need no key.

| Venue | Funding history | Hourly candles |
|---|---|---|
| Binance | `fapi.binance.com/fapi/v1/fundingRate` | `/fapi/v1/klines` |
| Aster | `fapi.asterdex.com/fapi/v1/fundingRate` | `/fapi/v1/klines` |
| Hyperliquid, tradeXYZ, Entropy | `api.hyperliquid.xyz/info` with `{"type":"fundingHistory"}` | same endpoint, `{"type":"candleSnapshot"}` |
| Lighter | `mainnet.zklighter.elliot.ai/api/v1/fundings` | `/api/v1/candles` |
| GRVT | `market-data.grvt.io/full/v1/funding` | `/full/v1/kline` |
| Pacifica | `api.pacifica.fi/api/v1/funding_rate/history` | `/api/v1/kline` |
| Extended | `api.starknet.extended.exchange/api/v1/info/{market}/funding` | `/api/v1/info/candles/{market}/trades` |
| Polymarket | `api.perpetuals.polymarket.com/v1/info/funding` | `/v1/info/klines` |
| Kraken Futures | `futures.kraken.com/derivatives/api/v4/historicalfundingrates` | `futures.kraken.com/api/charts/v1/trade/{symbol}/1h` |

Kalshi also publishes funding history for its perps (`external-api.kalshi.com/trade-api/v2/margin/funding_rates/historical`)
but no public price history was found, so it is not in this study. Binance figures before August 2025 in
section 1 come from a recorded market-data archive.

## Method notes and limitations

- **Currently listed markets only.** Markets delisted before the data was collected are mostly absent, so the
  sample leans towards survivors.
- **Coverage is uneven.** Hyperliquid-family long-tail markets below $0.5M a day were not collected, and most
  of their price history starts in May 2026. Polymarket starts in May 2026 and Kraken in late November 2025.
- **Weekly snapshots.** Gap statistics use one reading per venue pair per week so that observations do not
  overlap. They are still correlated across pairs that share a venue.
- **Prices are hourly last trades.** They are not executable quotes, and nothing here measures order-book
  depth.
- **Worst-hour figures** exclude prints that mostly reverse within two hours and moves above 60%, to remove
  bad ticks and splits. This also removes a few genuine extreme moves, so the tail is understated.
- **Fees** are indicative and change often.

## Reproducing the charts

`make_charts.py` builds every chart and `stats.json` (the numbers quoted above) from per-venue parquet files of
settled funding (`ts, symbol, rate`) and hourly candles (`ts, symbol, close, qvol`) pulled from the endpoints
listed above.

---

This is descriptive research, not investment advice. Perpetual futures are leveraged products, and several of
the venues covered are new.
