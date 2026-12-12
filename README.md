# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-11 (UTC)

**$133.99M** liquidated across 42,157 liquidation orders: $85.06M of longs, $48.93M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $38.99M | $26.21M | $12.78M | 1,801 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $20.85M | $14.37M | $6.48M | 1,174 |
| 3 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $5.71M | $3.13M | $2.57M | 772 |
| 4 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $4.93M | $3.67M | $1.25M | 748 |
| 5 | [ATUSDT](https://perpguard.com/binance-liquidations/ATUSDT) | $4.69M | $1.51M | $3.18M | 4,102 |
| 6 | BTCUSDC | $3.76M | $2.00M | $1.76M | 219 |
| 7 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $3.39M | $3.06M | $323.32K | 698 |
| 8 | [BTWUSDT](https://perpguard.com/binance-liquidations/BTWUSDT) | $2.78M | $157.13K | $2.62M | 1,141 |
| 9 | ETHUSDC | $2.69M | $1.28M | $1.41M | 143 |
| 10 | [BZUSDT](https://perpguard.com/binance-liquidations/BZUSDT) | $2.65M | $2.63M | $23.21K | 118 |
| 11 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $2.19M | $1.16M | $1.03M | 346 |
| 12 | [CLUSDT](https://perpguard.com/binance-liquidations/CLUSDT) | $2.08M | $2.06M | $15.06K | 237 |
| 13 | [MINIMAXUSDT](https://perpguard.com/binance-liquidations/MINIMAXUSDT) | $1.70M | $33.09K | $1.66M | 222 |
| 14 | [XAUUSDT](https://perpguard.com/binance-liquidations/XAUUSDT) | $1.70M | $1.08M | $614.67K | 399 |
| 15 | [EVAAUSDT](https://perpguard.com/binance-liquidations/EVAAUSDT) | $1.53M | $690.49K | $836.65K | 1,478 |

Largest single liquidations that day:

- $2.55M long on BTCUSDT at 46756.5, 02:50 UTC
- $1.81M long on ETHUSDT at 1449.19, 13:32 UTC
- $1.34M long on BTCUSDT at 46336.8, 07:48 UTC
- $1.27M long on BTCUSDT at 46267.4, 07:48 UTC
- $1.18M long on BTCUSDT at 46480.4, 03:00 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-11](https://perpguard.com/binance-liquidations/2026-12-11) | $133.99M | $85.06M | $48.93M | 42,157 |
| [2026-12-10](https://perpguard.com/binance-liquidations/2026-12-10) | $145.64M | $107.45M | $38.20M | 36,288 |
| [2026-12-09](https://perpguard.com/binance-liquidations/2026-12-09) | $245.17M | $94.62M | $150.56M | 43,766 |
| [2026-12-08](https://perpguard.com/binance-liquidations/2026-12-08) | $107.64M | $59.79M | $47.85M | 35,596 |
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-12 05:59 UTC._
<!-- data:end -->

## Files

| File | One row per |
|---|---|
| [`data/daily_totals.csv`](data/daily_totals.csv) | day: total, longs, shorts, number of liquidation orders |
| [`data/top_contracts.csv`](data/top_contracts.csv) | day and contract, for the 25 most liquidated contracts of the day |
| [`data/largest_liquidations.csv`](data/largest_liquidations.csv) | one of the 15 largest single liquidations of the day |
| [`data/daily/YYYY-MM-DD.json`](data/daily) | day, with the hour-by-hour breakdown |

Values are notional in USD (price × quantity of each liquidation order). "Longs" means long positions that were liquidated (forced sells); "shorts", short positions (forced buys).

## Where the numbers come from

[PerpGuard](https://perpguard.com/binance-liquidations) records Binance's public liquidation stream (`forceOrder`) around the clock. **Binance publishes at most one liquidation order per contract per second**, so in a fast move many liquidations never appear in the stream: every figure here is a **lower bound** of what was really liquidated. A day marked *partial* started before recording began.

The same data, live and per contract: [last 24 hours](https://perpguard.com/binance-liquidations), per contract (e.g. [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT)), and by day (e.g. [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07)). JSON API: `https://perpguard.com/api/binance/liquidations/days` and `https://perpguard.com/api/binance/liquidations/YYYY-MM-DD`.

## Use it

```python
import pandas as pd
url = "https://raw.githubusercontent.com/axeautomate1-ui/binance-futures-liquidations-daily/main/data/daily_totals.csv"
df = pd.read_csv(url, parse_dates=["date"])
```

`update.py` (standard library only) rebuilds everything from the API; `.github/workflows/daily.yml` runs it every day.

## Avoid being in tomorrow's table

Binance liquidates on the mark price and keeps the margin left in the position as a fee. The Telegram bot [@PerpGuard_Bot](https://perpguard.com/go/binance) warns you for free at 10%, 5% and 2% from your liquidation price, with no account and no API key: send `/alert BTCUSDT 52000` (your contract and liquidation price). Binance adds margin automatically only inside its Grid and DCA bots; for positions you open yourself, the same bot can [add margin before liquidation](https://perpguard.com/binance-auto-add-margin), within a daily cap you set. Related tools: [binance-liquidation-price](https://github.com/axeautomate1-ui/binance-liquidation-price) (exact liquidation price from Binance's margin brackets).

## License

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — please credit "PerpGuard (perpguard.com)". Code: MIT. Not affiliated with Binance.
