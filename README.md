# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-13 (UTC)

**$60.16M** liquidated across 25,339 liquidation orders: $25.92M of longs, $34.23M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $24.91M | $10.19M | $14.73M | 847 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $8.69M | $2.98M | $5.71M | 600 |
| 3 | BTCUSDC | $2.89M | $347.67K | $2.55M | 88 |
| 4 | [ATUSDT](https://perpguard.com/binance-liquidations/ATUSDT) | $2.05M | $1.36M | $693.27K | 1,873 |
| 5 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $1.59M | $981.61K | $609.62K | 267 |
| 6 | ETHUSDC | $1.41M | $163.52K | $1.24M | 71 |
| 7 | [INITUSDT](https://perpguard.com/binance-liquidations/INITUSDT) | $1.26M | $682.72K | $573.62K | 1,056 |
| 8 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $1.23M | $373.75K | $855.53K | 1,454 |
| 9 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $1.21M | $694.77K | $519.83K | 302 |
| 10 | [POWERUSDT](https://perpguard.com/binance-liquidations/POWERUSDT) | $1.20M | $613.45K | $583.86K | 1,428 |
| 11 | [RIVERUSDT](https://perpguard.com/binance-liquidations/RIVERUSDT) | $807.54K | $491.85K | $315.69K | 1,544 |
| 12 | [1000000MOGUSDT](https://perpguard.com/binance-liquidations/1000000MOGUSDT) | $715.04K | $381.92K | $333.12K | 1,319 |
| 13 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $637.89K | $275.76K | $362.13K | 186 |
| 14 | [BTWUSDT](https://perpguard.com/binance-liquidations/BTWUSDT) | $633.99K | $143.05K | $490.94K | 447 |
| 15 | [ICNTUSDT](https://perpguard.com/binance-liquidations/ICNTUSDT) | $514.97K | $220.22K | $294.75K | 851 |

Largest single liquidations that day:

- $1.86M short on BTCUSDT at 48669.9, 05:01 UTC
- $1.46M short on BTCUSDC at 48696.9, 05:01 UTC
- $1.38M long on BTCUSDT at 47614.8, 16:35 UTC
- $970.02K short on BTCUSDT at 48501.2, 05:01 UTC
- $818.48K short on ETHUSDC at 1488.14, 05:00 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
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

_Updated 2026-12-14 08:05 UTC._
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
