# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-08 (UTC)

**$107.64M** liquidated across 35,596 liquidation orders: $59.79M of longs, $47.85M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $44.67M | $23.79M | $20.88M | 1,904 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $19.56M | $12.90M | $6.66M | 1,309 |
| 3 | [ZETAUSDT](https://perpguard.com/binance-liquidations/ZETAUSDT) | $7.26M | $3.04M | $4.22M | 6,729 |
| 4 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $3.07M | $2.38M | $689.66K | 472 |
| 5 | BTCUSDC | $2.63M | $742.79K | $1.88M | 223 |
| 6 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $2.47M | $1.33M | $1.15M | 563 |
| 7 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $2.06M | $1.41M | $656.49K | 362 |
| 8 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $1.81M | $978.91K | $832.68K | 636 |
| 9 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $1.74M | $541.11K | $1.20M | 1,932 |
| 10 | [STRKUSDT](https://perpguard.com/binance-liquidations/STRKUSDT) | $1.53M | $940.78K | $584.94K | 1,232 |
| 11 | [ENAUSDT](https://perpguard.com/binance-liquidations/ENAUSDT) | $1.15M | $156.74K | $991.76K | 350 |
| 12 | [POWERUSDT](https://perpguard.com/binance-liquidations/POWERUSDT) | $1.04M | $532.57K | $506.85K | 1,399 |
| 13 | [1000PEPEUSDT](https://perpguard.com/binance-liquidations/1000PEPEUSDT) | $794.73K | $161.61K | $633.12K | 304 |
| 14 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $756.30K | $373.30K | $383.01K | 400 |
| 15 | ETHUSDC | $750.52K | $481.42K | $269.10K | 137 |

Largest single liquidations that day:

- $2.73M long on BTCUSDT at 46349.3, 16:00 UTC
- $2.45M long on ETHUSDT at 1408.11, 16:00 UTC
- $1.85M long on BTCUSDT at 46278.3, 16:00 UTC
- $1.43M short on BTCUSDT at 47726.6, 18:08 UTC
- $1.19M short on BTCUSDT at 47398.6, 18:06 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-08](https://perpguard.com/binance-liquidations/2026-12-08) | $107.64M | $59.79M | $47.85M | 35,596 |
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-09 11:45 UTC._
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
