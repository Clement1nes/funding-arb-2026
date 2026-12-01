# Funding Rate Dispersion Across Perpetual Futures Venues

Evidence from eleven trading venues, August 2025 to November 2026

Research Note, December 2026

## Abstract

This note documents the behaviour of funding rates on perpetual futures across eleven centralised and
decentralised venues between August 2025 and November 2026. Funding earned on a single venue has declined
to a level comparable with short-dated government bills: a short position in the Binance Bitcoin perpetual
received 3.4 per cent annualised in the first eleven months of 2026, against 30.6 per cent in 2021. Over the
same period, funding paid on identical contracts has differed materially from one venue to another. The
median absolute difference in seven-day funding between two venues listing the same contract was 2.9 per
cent per annum for Bitcoin, Ether and Solana, 6.3 per cent for other crypto-assets and 5.6 per cent for
contracts on traditional assets. Such differentials decay quickly, with more than half of the initial value
lost within one week, although their sign is persistent. We also report on transaction costs, on the
liquidity of listed contracts, on the distribution of extreme hourly price moves, and on a number of data
quality issues that affect any study of this kind. The note is descriptive and does not evaluate a trading
strategy.

## 1. Introduction

A perpetual future has no expiry. Its price is kept close to that of the underlying asset by a periodic
payment between holders of long and short positions, known as funding. When the contract trades above the
reference price, longs pay shorts, and conversely. Funding is therefore both a cost of holding a position
and a measure of the imbalance between leveraged buyers and sellers on a particular venue.

For several years the most common use of funding by market-neutral participants was the cash-and-carry
trade, in which a short perpetual position on one exchange is held against the underlying asset. Section 3
shows that the income from this trade has fallen substantially. The growth in the number of venues offering
perpetual contracts, including contracts on equities, commodities and indices, raises a different question,
namely how far funding on the same contract differs between venues, how long such differences last and what
it costs to trade on them. Sections 4 to 9 address these questions in turn. Section 10 describes data issues
encountered in the course of the work.

The principal observations are as follows.

1. Funding on the Binance Bitcoin perpetual averaged 3.4 per cent annualised in 2026 to November and 5.1 per
   cent in 2025, compared with 11.9 per cent in 2024.
2. Average 2026 funding on the Bitcoin perpetual ranged from 3.4 per cent to 8.1 per cent across nine venues.
   The difference between the highest and lowest venue averaged 4.9 percentage points and reached 10.4.
3. A funding differential above 20 per cent per annum was observed in 16.7 per cent of venue-pair weeks for
   other crypto-assets and 14.8 per cent for traditional-asset contracts, against 0.4 per cent for the three
   major crypto-assets.
4. A differential above 20 per cent retained, on average, 43 per cent of its value after one week and 8 per
   cent after eight weeks. Its sign was unchanged in 79 per cent of cases after one week and 59 per cent
   after eight.
5. On the decentralised venues, between 16 and 42 per cent of cross-listed contracts traded more than USD 0.5
   million per day in November 2026.
6. Some 61 per cent of contracts on other crypto-assets recorded at least one hourly price move in excess of
   20 per cent during the sample.

## 2. Data and Definitions

### 2.1 Sample

The sample runs from 1 August 2025 to 30 November 2026. Statistics described as relating to 2026 use the
period 1 January to 30 November 2026. The venues covered are Binance, Kraken Futures, Hyperliquid, tradeXYZ,
Entropy, Lighter, Aster, GRVT, Pacifica, Extended and Polymarket. tradeXYZ and Entropy are separate markets
operated on Hyperliquid's infrastructure. The sample comprises approximately 360 contracts listed on two or
more of these venues. For each contract and venue we collect settled funding payments and hourly price bars
(last traded price and traded value in US dollars) from the venue's public interface. Sources are listed in
Appendix A.

**Table 1. Venues in the sample**

| Venue | Contracts in sample | Usual funding interval | Indicative taker fee |
|---|---|---|---|
| Binance | 336 | 4 or 8 hours | 0.050% |
| Aster | 334 | 1 to 8 hours | 0.040% |
| Extended | 256 | 1 hour | 0.025% |
| Lighter | 199 | 1 hour | nil |
| GRVT | 178 | 4 or 8 hours | 0.045% |
| Kraken Futures | 144 | 1 hour | 0.050% |
| Polymarket | 91 | 1 hour | 0.040% |
| tradeXYZ | 81 | 1 hour | 0.009% |
| Pacifica | 79 | 1 hour | 0.040% |
| Hyperliquid | 71 | 1 hour | 0.045% |
| Entropy | 12 | 1 hour | 0.009% |

*Source: venue public interfaces; a public fee comparison dated 30 November 2026; base-tier schedules for
Binance and Kraken. Fees change frequently and should be verified.*

### 2.2 Definitions

Funding is quoted on an annualised basis throughout. A positive rate means that holders of long positions
pay holders of short positions. The funding differential, or gap, between two venues is the difference in
funding accumulated over the preceding seven days on the same contract, annualised. Differentials are
sampled once a week so that successive observations do not overlap.

Contracts are assigned to three groups. Major crypto-assets are Bitcoin, Ether and Solana. Traditional-asset
contracts are those listed on tradeXYZ or Entropy, which list such contracts exclusively, together with
contracts on gold, silver, platinum, palladium, copper, crude oil, natural gas and equity indices on other
venues. All remaining contracts are classified as other crypto-assets.

## 3. The Decline of Single-Venue Carry

Exhibit 1 shows the funding received in each calendar year by a short position in the Binance
USDT-margined Bitcoin and Ether perpetuals. Income of 17 to 38 per cent per annum in 2020 and 2021 fell to
low single digits in 2022, recovered partially in 2023 and 2024, and has since declined again. In 2026 to
November the figures were 3.4 per cent for Bitcoin and 2.2 per cent for Ether, before transaction costs,
financing costs and any allowance for counterparty risk.

**Exhibit 1. Annualised funding on Binance Bitcoin and Ether perpetuals, by calendar year**

![Exhibit 1](charts/09_binance_carry_history.png)

*Source: Binance; recorded market-data archive for periods before August 2025; author's calculations.
Settled funding, annualised, in per cent. 2026 covers January to November.*

**Table 2. Annualised funding on Binance perpetuals**

| Year | Bitcoin | Ether |
|---|---|---|
| 2020 | 17.2% | 27.4% |
| 2021 | 30.6% | 37.6% |
| 2022 | 4.2% | 0.8% |
| 2023 | 7.9% | 8.3% |
| 2024 | 11.9% | 13.0% |
| 2025 | 5.1% | 4.9% |
| 2026 (to November) | 3.4% | 2.2% |

*Source: as Exhibit 1.*

## 4. Dispersion of Funding Across Venues

### 4.1 Bitcoin

Exhibit 2 plots trailing thirty-day funding on the Bitcoin perpetual. The shaded area is the range across
venues. Although Bitcoin is the most actively arbitraged contract in the market, funding differs
persistently between venues. Table 3 reports the 2026 averages. The two centralised exchanges record the
lowest funding and the decentralised venues the highest. The difference between the highest and lowest
venue averaged 4.9 percentage points during 2026, with a maximum of 10.4. Data for Polymarket begin in May
2026.

**Exhibit 2. Trailing thirty-day funding on the Bitcoin perpetual, annualised**

![Exhibit 2](charts/01_btc_funding_by_venue.png)

*Source: venue public interfaces; author's calculations. Per cent per annum; positive values indicate that
longs pay shorts.*

**Table 3. Average funding on the Bitcoin perpetual, 2026**

| Venue | Average annualised funding |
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

*Source: as Exhibit 2. January to November 2026.*

### 4.2 Level and dispersion by asset group

Exhibit 3 shows the median monthly funding rate across all listed markets in each group, together with the
interquartile range. Median funding in 2026 was similar across groups, at 4.6 per cent for the major
crypto-assets, 5.5 per cent for other crypto-assets and 6.0 per cent for traditional-asset contracts. The
dispersion around the median differs considerably, as Table 4 shows. Funding on other crypto-assets is
distributed on both sides of zero, whereas funding on traditional-asset contracts is skewed towards
positive values. The interquartile range for traditional-asset contracts is unstable in late 2025, when few
such contracts were listed.

**Exhibit 3. Median monthly funding by asset group, with interquartile range**

![Exhibit 3](charts/02_funding_by_asset_class.png)

*Source: venue public interfaces; author's calculations. Per cent per annum. Shaded areas show the middle
50 per cent of markets.*

**Table 4. Distribution of monthly funding across markets, 2026**

| Group | 10th percentile | Median | 90th percentile | Market-months with negative funding |
|---|---|---|---|---|
| Major crypto-assets | −2.8% | 4.6% | 8.7% | 23% |
| Other crypto-assets | −24.3% | 5.5% | 21.0% | 31% |
| Traditional assets | −4.1% | 6.0% | 23.0% | 16% |

*Source: as Exhibit 3.*

### 4.3 Size of funding differentials

Exhibit 4 and Table 5 describe the distribution of the absolute funding differential between pairs of venues
listing the same contract. Each observation is one contract on one pair of venues in one week of 2026. For
the major crypto-assets the median differential is 2.9 per cent per annum and differentials above 20 per cent
are rare. For the other two groups the median is approximately 6 per cent, and roughly one observation in
six exceeds 20 per cent.

**Exhibit 4. Share of venue-pair weeks in which the funding differential exceeds a given level, 2026**

![Exhibit 4](charts/03_gap_distribution.png)

*Source: venue public interfaces; author's calculations. Absolute seven-day funding differential,
annualised; weekly observations.*

**Table 5. Absolute funding differential between venue pairs, 2026**

| Group | Observations | Median | 90th percentile | Above 10% | Above 20% | Above 50% |
|---|---|---|---|---|---|---|
| Major crypto-assets | 4,640 | 2.9% | 7.8% | 4.9% | 0.4% | 0.0% |
| Other crypto-assets | 92,985 | 6.3% | 28.2% | 35.8% | 16.7% | 4.2% |
| Traditional assets | 34,112 | 5.6% | 27.7% | 30.7% | 14.8% | 4.2% |

*Source: as Exhibit 4. Observations are venue-pair weeks.*

## 5. Venue Effects

To examine whether particular venues are systematically expensive or cheap for holders of long positions,
we compare funding on each venue with the median funding on the other venues listing the same contract,
restricting the comparison to contracts listed on at least three venues. Exhibit 5 and Table 6 report the
median difference. Most venues lie within two percentage points of their peers. The largest deviations are
recorded by the two venues with the shortest histories. On Kraken Futures, funding on other crypto-assets
is 8.2 points below that of other venues and funding on traditional-asset contracts 8.3 points above;
Polymarket shows a similar pattern of smaller magnitude. Two qualifications apply. Kraken's public funding
history extends to approximately one year, and its equity contracts reference tokenised shares, which may
not behave in the same way as the index-priced equity contracts listed elsewhere.

**Exhibit 5. Median funding relative to other venues listing the same contract, 2026**

![Exhibit 5](charts/04_venue_premium.png)

*Source: venue public interfaces; author's calculations. Percentage points per annum; positive values
indicate that longs pay more than on other venues. Contracts listed on three or more venues.*

**Table 6. Median funding relative to other venues, 2026 (percentage points per annum)**

| Venue | Other crypto-assets | Traditional assets |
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

*Source: as Exhibit 5.*

## 6. Persistence of Funding Differentials

We identify every venue-pair week in 2026 in which the differential exceeded a threshold of 10, 20 or 50 per
cent per annum, and follow the same pair over the following eight non-overlapping weeks, measuring the
differential in the direction of the initial observation. The results are shown in Exhibit 6 and Table 7.

Differentials decline rapidly. On average, between 37 and 48 per cent of the initial value remains after one
week, and larger differentials decay faster. The sign of the differential is more persistent than its size:
it is unchanged in approximately four cases in five after one week and three in five after eight weeks.
Some part of the initial decline is a statistical consequence of conditioning on an extreme observation.

**Exhibit 6. Average funding differential in subsequent weeks, as a percentage of the initial differential**

![Exhibit 6](charts/05_gap_persistence.png)

*Source: venue public interfaces; author's calculations. Venue pairs, 2026; non-overlapping weekly
observations.*

**Table 7. Persistence of funding differentials, 2026**

| Initial differential | Episodes | Average initial value | Remaining after 1 week | After 4 weeks | After 8 weeks | Same sign after 1 / 4 / 8 weeks |
|---|---|---|---|---|---|---|
| Above 10% | 44,018 | 32% | 48% | 22% | 12% | 80% / 68% / 62% |
| Above 20% | 20,566 | 53% | 43% | 18% | 8% | 79% / 65% / 59% |
| Above 50% | 5,319 | 119% | 37% | 13% | 4% | 76% / 61% / 54% |

*Source: as Exhibit 6.*

## 7. Transaction Costs and Holding Periods

Exploiting a funding differential requires four transactions, namely the opening and closing of a position
on each of two venues. Exhibit 7 and Table 8 show the number of days of funding required to recover the
round-trip cost at various levels of cost and differential, on the assumption that the differential remains
at its initial level. Given the rate of decay reported in Section 6, this assumption is favourable, and the
holding periods shown should be regarded as lower bounds.

**Exhibit 7. Days of funding required to recover round-trip transaction costs**

![Exhibit 7](charts/06_breakeven_days.png)

*Source: author's calculations. Logarithmic vertical scale. Assumes a constant differential.*

**Table 8. Days required to recover round-trip costs**

| Round-trip cost | 10% differential | 20% differential | 50% differential |
|---|---|---|---|
| 6 basis points | 2.2 | 1.1 | 0.4 |
| 20 basis points | 7.3 | 3.6 | 1.5 |
| 40 basis points | 14.6 | 7.3 | 2.9 |

*Source: author's calculations. Six basis points corresponds to venues charging no or minimal fees with
narrow spreads; 20 basis points to a typical pair of decentralised venues at taker rates; 40 basis points
to thinly traded traditional-asset contracts.*

## 8. Liquidity of Listed Contracts

Funding rates are published for every listed contract irrespective of trading activity. Exhibit 8 and Table
9 classify cross-listed contracts by average daily traded value during the final thirty days of the sample.
On Binance, 332 of 336 contracts traded more than USD 0.5 million per day. On the other venues the
proportion ranges from 16 per cent (Aster and Pacifica) to 46 per cent (Kraken Futures). A large funding
differential on a contract that scarcely trades cannot be acted upon in meaningful size. Hyperliquid,
tradeXYZ and Entropy are omitted from this section because only their contracts trading above USD 0.5
million per day were collected.

**Exhibit 8. Cross-listed contracts by average daily traded value, November 2026**

![Exhibit 8](charts/07_liquidity_of_listings.png)

*Source: venue public interfaces; author's calculations. Number of contracts; thirty-day average daily
traded value.*

**Table 9. Liquidity of cross-listed contracts, November 2026**

| Venue | Contracts | Above USD 0.5m per day | Above USD 5m per day |
|---|---|---|---|
| Binance | 336 | 332 | 215 |
| Aster | 334 | 53 | 12 |
| Extended | 256 | 54 | 6 |
| Lighter | 191 | 69 | 30 |
| GRVT | 178 | 69 | 8 |
| Kraken Futures | 144 | 66 | 8 |
| Polymarket | 91 | 38 | 4 |
| Pacifica | 75 | 12 | 5 |

*Source: as Exhibit 8.*

## 9. Extreme Price Moves and Leverage

A position hedged across two venues is margined separately on each. A gain on one venue is not available to
support a loss on the other until funds have been transferred, so the relevant risk measure is the extent to
which a single leg can move before margin can be replenished. Exhibit 9 shows, for each group, the
proportion of contracts whose largest hourly price move during the sample exceeded a given size. A move of
20 per cent exhausts the margin of a position leveraged five times, and a move of 33 per cent that of a
position leveraged three times.

The median largest hourly move was 6.4 per cent for the major crypto-assets, 9.5 per cent for
traditional-asset contracts and 24.2 per cent for other crypto-assets. Some 61 per cent of contracts in the
last group recorded an hourly move above 20 per cent, and 24 per cent a move above 33 per cent. The sample
includes the market dislocation of 10 October 2025. The figures are based on hourly closing prices, and
moves within the hour will have been larger.

**Exhibit 9. Proportion of contracts with a largest hourly price move above a given size**

![Exhibit 9](charts/08_worst_hour_by_class.png)

*Source: venue public interfaces; author's calculations. Each contract measured on its most actively traded
venue, August 2025 to November 2026. Price prints that largely reverse within two hours and moves above 60
per cent are excluded.*

**Table 10. Largest hourly price move per contract**

| Group | Contracts | Median | Above 10% | Above 20% | Above 33% |
|---|---|---|---|---|---|
| Major crypto-assets | 3 | 6.4% | 0% | 0% | 0% |
| Other crypto-assets | 265 | 24.2% | 83% | 61% | 24% |
| Traditional assets | 84 | 9.5% | 45% | 8% | 1% |

*Source: as Exhibit 9.*

## 10. Data Quality Considerations

The following issues were encountered in the source data. Each can give rise to spurious funding income or
spurious price moves if left uncorrected.

1. Delisted contracts. Several venues continue to publish a funding rate, and in some cases price bars with
   no traded volume, for months after a contract has ceased trading. In one instance a venue listed an active
   and a delisted crude oil contract under similar names; the delisted contract showed constant funding of
   3.5 per cent per annum while the active contract averaged approximately −27 per cent. Contracts should be
   filtered on listing status, and a contract with no trades for 24 hours treated as inactive.
2. Corporate actions. A stock split of eight for one was applied six hours apart on two venues, producing an
   apparent price move of 87 per cent first on one venue and then on the other.
3. Ambiguous tickers. A small number of ticker symbols refer to unrelated assets on different venues. The
   stability of the price ratio between venues should be verified before two listings are treated as the
   same contract.
4. Contract multipliers. The same asset may be listed with different multipliers, for example as PEPE, kPEPE
   and 1000PEPE. Returns and funding rates are unaffected, but price levels are not directly comparable.
5. Erroneous prints. Isolated price prints of 50 per cent or more that reverse within one or two hours occur
   on individual venues, including on actively traded contracts.
6. Bars without trades. Many venues publish an hourly bar whether or not a trade occurred. The last traded
   price from an hour without volume is not a price at which business could have been done.
7. Funding intervals. Intervals of one, four and eight hours are all in use, sometimes on the same venue,
   and individual contracts change interval. Payments should be summed over time and no fixed interval
   assumed.
8. Units and sign conventions. Most venues report funding as a fraction. GRVT and Lighter report a
   percentage, and Lighter reports an unsigned rate together with a field indicating which side pays.
9. Depth of history. Hyperliquid provides only the most recent 5,000 bars per contract and Kraken Futures
   approximately one year of funding. Settled funding on GRVT is available from October 2025.

## 11. Concluding Remarks

Funding income on a single venue has fallen to a level that offers little compensation over risk-free
rates. Funding on the same contract nevertheless differs between venues, modestly for the major
crypto-assets and substantially for other crypto-assets and for contracts on traditional assets. These
differentials are short-lived in size but persistent in direction. Their economic significance is limited by
transaction costs, by the small number of listed contracts that trade actively, and by the size of the price
moves to which an individual leg of a hedged position is exposed. The data also require careful treatment
before any inference is drawn.

The analysis has several limitations. The sample consists largely of contracts that were still listed when
the data were collected, and is therefore subject to survivorship. Coverage is uneven: thinly traded
contracts on Hyperliquid, tradeXYZ and Entropy were not collected and most of their price history begins in
May 2026, while data for Polymarket and Kraken Futures begin in May 2026 and late November 2025
respectively. Weekly observations of differentials do not overlap in time but remain correlated across
pairs that share a venue. Prices are last traded prices at hourly frequency and not executable quotations;
order-book depth is not measured. Fee schedules are indicative.

## Appendix A. Data Sources

All interfaces listed are public and require no credentials.

| Venue | Funding history | Hourly price bars |
|---|---|---|
| Binance | `fapi.binance.com/fapi/v1/fundingRate` | `/fapi/v1/klines` |
| Aster | `fapi.asterdex.com/fapi/v1/fundingRate` | `/fapi/v1/klines` |
| Hyperliquid, tradeXYZ, Entropy | `api.hyperliquid.xyz/info` (`fundingHistory`) | `api.hyperliquid.xyz/info` (`candleSnapshot`) |
| Lighter | `mainnet.zklighter.elliot.ai/api/v1/fundings` | `/api/v1/candles` |
| GRVT | `market-data.grvt.io/full/v1/funding` | `/full/v1/kline` |
| Pacifica | `api.pacifica.fi/api/v1/funding_rate/history` | `/api/v1/kline` |
| Extended | `api.starknet.extended.exchange/api/v1/info/{market}/funding` | `/api/v1/info/candles/{market}/trades` |
| Polymarket | `api.perpetuals.polymarket.com/v1/info/funding` | `/v1/info/klines` |
| Kraken Futures | `futures.kraken.com/derivatives/api/v4/historicalfundingrates` | `futures.kraken.com/api/charts/v1/trade/{symbol}/1h` |

Kalshi publishes funding history for its perpetual contracts but no public price history was identified,
and it is excluded from the sample. Binance funding before August 2025 is taken from a recorded market-data
archive.

## Appendix B. Replication

The exhibits and the statistics quoted in the text are produced by `make_charts.py` from per-venue files of
settled funding (`ts, symbol, rate`) and hourly price bars (`ts, symbol, close, qvol`) obtained from the
sources in Appendix A. The statistics are written to `stats.json`. The PDF version of this note is produced
by `make_pdf.py`.

---

This note is provided for information only and does not constitute investment advice or a recommendation to
buy or sell any instrument. Perpetual futures are leveraged products. Several of the venues discussed have
short operating histories. Released under the MIT licence.
