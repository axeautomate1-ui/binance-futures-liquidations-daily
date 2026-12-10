# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-09 (UTC)

**$245.17M** liquidated across 43,766 liquidation orders: $94.62M of longs, $150.56M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $121.47M | $34.68M | $86.79M | 2,450 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $48.94M | $21.94M | $27.00M | 1,741 |
| 3 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $5.86M | $3.36M | $2.50M | 838 |
| 4 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $5.77M | $2.20M | $3.57M | 774 |
| 5 | [XAUUSDT](https://perpguard.com/binance-liquidations/XAUUSDT) | $4.90M | $967.12K | $3.93M | 634 |
| 6 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $4.69M | $2.08M | $2.61M | 899 |
| 7 | BTCUSDC | $3.98M | $1.03M | $2.94M | 342 |
| 8 | [NVDAUSDT](https://perpguard.com/binance-liquidations/NVDAUSDT) | $3.72M | $2.52M | $1.20M | 474 |
| 9 | [IOTXUSDT](https://perpguard.com/binance-liquidations/IOTXUSDT) | $3.65M | $1.16M | $2.48M | 2,812 |
| 10 | [ZETAUSDT](https://perpguard.com/binance-liquidations/ZETAUSDT) | $3.45M | $1.82M | $1.63M | 3,719 |
| 11 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $2.56M | $831.30K | $1.73M | 2,538 |
| 12 | ETHUSDC | $2.51M | $601.02K | $1.90M | 273 |
| 13 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $2.32M | $1.30M | $1.02M | 475 |
| 14 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $1.71M | $880.45K | $831.59K | 605 |
| 15 | [1000PEPEUSDT](https://perpguard.com/binance-liquidations/1000PEPEUSDT) | $1.37M | $1.08M | $291.25K | 350 |

Largest single liquidations that day:

- $11.44M long on BTCUSDT at 49720.3, 19:06 UTC
- $10.33M long on ETHUSDT at 1475.9, 19:06 UTC
- $7.74M short on BTCUSDT at 50590.5, 14:53 UTC
- $5.25M short on BTCUSDT at 50696.4, 14:54 UTC
- $4.21M short on BTCUSDT at 48931.4, 10:21 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-09](https://perpguard.com/binance-liquidations/2026-12-09) | $245.17M | $94.62M | $150.56M | 43,766 |
| [2026-12-08](https://perpguard.com/binance-liquidations/2026-12-08) | $107.64M | $59.79M | $47.85M | 35,596 |
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-10 14:38 UTC._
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
