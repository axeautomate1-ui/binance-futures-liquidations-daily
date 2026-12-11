# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-10 (UTC)

**$145.64M** liquidated across 36,288 liquidation orders: $107.45M of longs, $38.20M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $62.20M | $43.80M | $18.40M | 2,011 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $22.56M | $17.29M | $5.28M | 1,264 |
| 3 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $7.26M | $6.03M | $1.23M | 993 |
| 4 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $4.16M | $3.82M | $340.14K | 626 |
| 5 | [XAUUSDT](https://perpguard.com/binance-liquidations/XAUUSDT) | $2.88M | $2.37M | $505.36K | 533 |
| 6 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $2.78M | $1.53M | $1.25M | 780 |
| 7 | [IOTXUSDT](https://perpguard.com/binance-liquidations/IOTXUSDT) | $2.69M | $875.58K | $1.81M | 2,441 |
| 8 | [NVDAUSDT](https://perpguard.com/binance-liquidations/NVDAUSDT) | $2.34M | $2.31M | $29.92K | 473 |
| 9 | BTCUSDC | $2.26M | $1.87M | $385.47K | 258 |
| 10 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $2.24M | $1.95M | $285.89K | 463 |
| 11 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $1.91M | $685.20K | $1.23M | 1,992 |
| 12 | [UMAUSDT](https://perpguard.com/binance-liquidations/UMAUSDT) | $1.76M | $943.86K | $813.08K | 1,871 |
| 13 | [XAGUSDT](https://perpguard.com/binance-liquidations/XAGUSDT) | $1.72M | $1.60M | $118.89K | 238 |
| 14 | [POWERUSDT](https://perpguard.com/binance-liquidations/POWERUSDT) | $1.20M | $557.85K | $640.03K | 1,216 |
| 15 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $1.17M | $984.14K | $189.07K | 446 |

Largest single liquidations that day:

- $3.76M long on BTCUSDT at 46766.8, 23:00 UTC
- $2.95M long on BTCUSDT at 46698.3, 23:00 UTC
- $2.44M long on ETHUSDT at 1445.61, 15:07 UTC
- $2.43M short on BTCUSDT at 48554.1, 13:04 UTC
- $1.72M short on BTCUSDT at 47691.2, 16:46 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-10](https://perpguard.com/binance-liquidations/2026-12-10) | $145.64M | $107.45M | $38.20M | 36,288 |
| [2026-12-09](https://perpguard.com/binance-liquidations/2026-12-09) | $245.17M | $94.62M | $150.56M | 43,766 |
| [2026-12-08](https://perpguard.com/binance-liquidations/2026-12-08) | $107.64M | $59.79M | $47.85M | 35,596 |
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-11 12:07 UTC._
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
