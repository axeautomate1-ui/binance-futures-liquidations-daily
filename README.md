# Binance Futures liquidations, daily

Daily totals of liquidations on Binance USDⓈ-M perpetual futures: how much was liquidated each UTC day, longs versus shorts, the 25 most liquidated contracts and the largest single liquidations. Updated automatically every day after midnight UTC.

<!-- data:start -->
### Latest day: 2026-12-12 (UTC)

**$51.36M** liquidated across 23,429 liquidation orders: $16.66M of longs, $34.70M of shorts.

| # | Contract | Liquidated | Longs | Shorts | Orders |
|---|---|---:|---:|---:|---:|
| 1 | [BTCUSDT](https://perpguard.com/binance-liquidations/BTCUSDT) | $19.27M | $3.14M | $16.12M | 742 |
| 2 | [ETHUSDT](https://perpguard.com/binance-liquidations/ETHUSDT) | $8.85M | $1.58M | $7.27M | 447 |
| 3 | [RIVERUSDT](https://perpguard.com/binance-liquidations/RIVERUSDT) | $2.30M | $1.17M | $1.13M | 2,835 |
| 4 | [BTWUSDT](https://perpguard.com/binance-liquidations/BTWUSDT) | $2.23M | $720.11K | $1.51M | 1,210 |
| 5 | [ATUSDT](https://perpguard.com/binance-liquidations/ATUSDT) | $2.00M | $746.48K | $1.25M | 2,306 |
| 6 | [SOLUSDT](https://perpguard.com/binance-liquidations/SOLUSDT) | $1.42M | $999.51K | $419.94K | 227 |
| 7 | [ZECUSDT](https://perpguard.com/binance-liquidations/ZECUSDT) | $1.30M | $429.05K | $872.48K | 339 |
| 8 | [EDENUSDT](https://perpguard.com/binance-liquidations/EDENUSDT) | $1.05M | $416.57K | $632.54K | 1,387 |
| 9 | [1000PEPEUSDT](https://perpguard.com/binance-liquidations/1000PEPEUSDT) | $813.88K | $745.97K | $67.91K | 174 |
| 10 | BTCUSDC | $798.80K | $64.14K | $734.66K | 108 |
| 11 | [EVAAUSDT](https://perpguard.com/binance-liquidations/EVAAUSDT) | $683.18K | $331.87K | $351.32K | 709 |
| 12 | ETHUSDC | $495.77K | $119.92K | $375.85K | 69 |
| 13 | [GIGGLEUSDT](https://perpguard.com/binance-liquidations/GIGGLEUSDT) | $466.90K | $289.82K | $177.08K | 602 |
| 14 | [XRPUSDT](https://perpguard.com/binance-liquidations/XRPUSDT) | $448.27K | $241.40K | $206.88K | 162 |
| 15 | [BARDUSDT](https://perpguard.com/binance-liquidations/BARDUSDT) | $416.52K | $199.42K | $217.11K | 441 |

Largest single liquidations that day:

- $1.89M short on BTCUSDT at 47202.8, 00:05 UTC
- $1.58M short on ETHUSDT at 1452.7, 00:05 UTC
- $863.31K short on BTCUSDT at 48229.4, 15:21 UTC
- $845.06K short on BTCUSDT at 47020.9, 00:05 UTC
- $759.78K short on BTCUSDT at 47751.6, 09:12 UTC

### Daily totals

| Date (UTC) | Liquidated | Longs | Shorts | Orders |
|---|---:|---:|---:|---:|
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

_Updated 2026-12-13 13:40 UTC._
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
