# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-14 (UTC)

**$187.83M** liquidated across 47,768 liquidation orders: $157.50M of longs, $30.33M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $54.51M | $46.36M | $8.15M | 1,670 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $33.64M | $28.80M | $4.85M | 1,336 |
| 3 | BTCUSDC | $13.14M | $12.71M | $435.34K | 227 |
| 4 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $7.48M | $7.22M | $263.21K | 757 |
| 5 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $6.60M | $6.11M | $491.61K | 632 |
| 6 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $4.81M | $3.74M | $1.07M | 738 |
| 7 | ETHUSDC | $3.64M | $3.52M | $122.71K | 215 |
| 8 | [NEARUSDT](https://perpguard.com/binance-liquidations/NEARUSDT) | $3.25M | $3.19M | $63.29K | 379 |
| 9 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $3.23M | $3.15M | $79.52K | 498 |
| 10 | [XAUUSDT](https://perpguard.com/binance-liquidations/XAUUSDT) | $2.98M | $2.82M | $157.33K | 621 |
| 11 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $2.79M | $1.84M | $956.76K | 428 |
| 12 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $2.49M | $621.65K | $1.87M | 2,308 |
| 13 | [ANTUSDT](https://perpguard.com/binance-liquidations/ANTUSDT) | $1.95M | $129.38K | $1.82M | 373 |
| 14 | [MIRAUSDT](https://perpguard.com/binance-liquidations/MIRAUSDT) | $1.94M | $1.01M | $934.07K | 1,986 |
| 15 | [XAGUSDT](https://perpguard.com/binance-liquidations/XAGUSDT) | $1.89M | $1.87M | $21.35K | 225 |

Largest single liquidations that day:

- $8.84M long on BTCUSDC at 45145.8, 22:47 UTC
- $2.90M long on BTCUSDT at 46630.3, 16:46 UTC
- $2.31M long on BTCUSDT at 46046.8, 22:33 UTC
- $1.71M long on ETHUSDT at 1394.29, 22:33 UTC
- $1.32M long on BTCUSDT at 45509.9, 22:45 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-14](https://perpguard.com/binance-liquidations/2026-12-14) | $187.83M | $157.50M | $30.33M | 47,768 |
| [2026-12-13](https://perpguard.com/binance-liquidations/2026-12-13) | $60.16M | $25.92M | $34.23M | 25,339 |
| [2026-12-12](https://perpguard.com/binance-liquidations/2026-12-12) | $51.36M | $16.66M | $34.70M | 23,429 |
| [2026-12-11](https://perpguard.com/binance-liquidations/2026-12-11) | $133.99M | $85.06M | $48.93M | 42,157 |
| [2026-12-10](https://perpguard.com/binance-liquidations/2026-12-10) | $145.64M | $107.45M | $38.20M | 36,288 |
| [2026-12-09](https://perpguard.com/binance-liquidations/2026-12-09) | $245.17M | $94.62M | $150.56M | 43,766 |
| [2026-12-08](https://perpguard.com/binance-liquidations/2026-12-08) | $107.64M | $59.79M | $47.85M | 35,596 |
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-15 10:12 UTC._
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
