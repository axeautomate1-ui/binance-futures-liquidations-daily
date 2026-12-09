# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-07 (UTC)

**$183.44M** liquidated across 41,187 liquidation orders: $94.99M of longs, $88.45M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $87.88M | $33.14M | $54.74M | 2,932 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $24.26M | $10.87M | $13.38M | 1,842 |
| 3 | [SOXLUSDT](https://perpguard.com/binance-liquidations/SOXLUSDT) | $6.36M | $5.90M | $460.16K | 877 |
| 4 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $5.17M | $3.93M | $1.24M | 1,125 |
| 5 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $4.99M | $3.96M | $1.03M | 877 |
| 6 | [SNDKUSDT](https://perpguard.com/binance-liquidations/SNDKUSDT) | $4.46M | $4.26M | $195.06K | 538 |
| 7 | BTCUSDC | $3.41M | $1.40M | $2.00M | 393 |
| 8 | [NVDAUSDT](https://perpguard.com/binance-liquidations/NVDAUSDT) | $3.35M | $3.22M | $133.92K | 563 |
| 9 | [STRKUSDT](https://perpguard.com/binance-liquidations/STRKUSDT) | $2.86M | $1.37M | $1.48M | 2,026 |
| 10 | [ZETAUSDT](https://perpguard.com/binance-liquidations/ZETAUSDT) | $2.41M | $1.16M | $1.25M | 2,709 |
| 11 | [POWERUSDT](https://perpguard.com/binance-liquidations/POWERUSDT) | $2.39M | $1.12M | $1.26M | 2,553 |
| 12 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $2.36M | $1.31M | $1.05M | 669 |
| 13 | ETHUSDC | $2.26M | $1.40M | $865.52K | 258 |
| 14 | [XAUUSDT](https://perpguard.com/binance-liquidations/XAUUSDT) | $1.79M | $613.40K | $1.18M | 449 |
| 15 | [DOGEUSDT](https://perpguard.com/binance-liquidations/DOGEUSDT) | $1.41M | $1.19M | $220.98K | 263 |

Largest single liquidations that day:

- $3.00M short on BTCUSDT at 48203.8, 06:18 UTC
- $2.58M short on BTCUSDT at 47276.7, 02:01 UTC
- $2.43M long on BTCUSDT at 47325.4, 11:46 UTC
- $1.76M short on BTCUSDT at 48141.7, 06:11 UTC
- $1.53M short on BTCUSDT at 48471.3, 08:30 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
| [2026-12-07](https://perpguard.com/binance-liquidations/2026-12-07) | $183.44M | $94.99M | $88.45M | 41,187 |
| [2026-12-06](https://perpguard.com/binance-liquidations/2026-12-06) | $169.25M | $51.25M | $118.00M | 38,272 |
| [2026-12-05](https://perpguard.com/binance-liquidations/2026-12-05) | $492.05M | $304.66M | $187.39M | 69,653 |
| [2026-12-04](https://perpguard.com/binance-liquidations/2026-12-04) | $1.29B | $1.13B | $160.34M | 160,628 |
| [2026-12-03](https://perpguard.com/binance-liquidations/2026-12-03) *(partial day)* | $128.03M | $74.55M | $53.47M | 18,038 |

_Updated 2026-12-08 23:08 UTC._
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
