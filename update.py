"""Fetch finished UTC days of Binance USDS-M futures liquidations and rebuild the CSV files and README.

Standard library only. Source: PerpGuard's public API, which records Binance's public
liquidation stream (forceOrder). Run daily by .github/workflows/daily.yml.
"""
from __future__ import annotations

import calendar
import csv
import json
import time
import urllib.request
from pathlib import Path

API = "https://perpguard.com/api/binance/liquidations"
SITE = "https://perpguard.com"
ROOT = Path(__file__).resolve().parent
DAILY = ROOT / "data" / "daily"
UA = {"User-Agent": "binance-futures-liquidations-daily/1.0 (+https://github.com)"}
START, END = "<!-- data:start -->", "<!-- data:end -->"


def get(url: str):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def usd(x: float) -> str:
    for unit, div in (("B", 1e9), ("M", 1e6), ("K", 1e3)):
        if abs(x) >= div:
            return f"${x / div:,.2f}{unit}"
    return f"${x:,.0f}"


def utc(ms: int) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.gmtime(ms / 1000))


def fetch() -> int:
    DAILY.mkdir(parents=True, exist_ok=True)
    added = 0
    for day in get(f"{API}/days")["jours"]:
        path = DAILY / f"{day}.json"
        if path.exists():
            continue
        path.write_text(json.dumps(get(f"{API}/{day}"), indent=1) + "\n", encoding="utf-8")
        added += 1
    return added


def load() -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(DAILY.glob("*.json"))]


def write_csv(days: list[dict]) -> None:
    with (ROOT / "data" / "daily_totals.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "total_usd", "longs_usd", "shorts_usd", "liquidations", "covered_from_utc"])
        for d in days:
            w.writerow([d["jour"], round(d["total"], 2), round(d["long"], 2), round(d["short"], 2), d["nombre"],
                        utc(d["couvert_depuis"])])
    with (ROOT / "data" / "top_contracts.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "rank", "symbol", "total_usd", "longs_usd", "shorts_usd", "liquidations"])
        for d in days:
            for i, c in enumerate(d["contrats"], 1):
                w.writerow([d["jour"], i, c["s"], round(c["long"] + c["short"], 2), round(c["long"], 2),
                            round(c["short"], 2), c["n"]])
    with (ROOT / "data" / "largest_liquidations.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "time_utc", "symbol", "side_liquidated", "price", "value_usd"])
        for d in days:
            for x in d.get("plus_grosses", []):
                w.writerow([d["jour"], utc(x["t"]), x["s"], x["sens"], x["prix"], round(x["v"], 2)])


def section(days: list[dict]) -> str:
    last = days[-1]
    lines = [f"### Latest day: {last['jour']} (UTC)", "",
             f"**{usd(last['total'])}** liquidated across {last['nombre']:,} liquidation orders: "
             f"{usd(last['long'])} of longs, {usd(last['short'])} of shorts.", "",
             "| # | Contract | Liquidated | Longs | Shorts | Orders |", "|---|---|---:|---:|---:|---:|"]
    for i, c in enumerate(last["contrats"][:15], 1):
        s = c["s"]
        name = f"[{s}]({SITE}/binance-liquidations/{s})" if s.endswith("USDT") else s
        lines.append(f"| {i} | {name} | {usd(c['long'] + c['short'])} | {usd(c['long'])} | {usd(c['short'])} | {c['n']:,} |")
    big = last.get("plus_grosses", [])[:5]
    if big:
        lines += ["", "Largest single liquidations that day:", ""]
        lines += [f"- {usd(x['v'])} {x['sens']} on {x['s']} at {x['prix']:g}, {utc(x['t'])[11:]} UTC" for x in big]
    lines += ["", "### Daily totals", "", "| Date (UTC) | Liquidated | Longs | Shorts | Orders |",
              "|---|---:|---:|---:|---:|"]
    for d in reversed(days[-30:]):
        note = " *(partial day)*" if d["couvert_depuis"] > calendar.timegm(time.strptime(d["jour"], "%Y-%m-%d")) * 1000 else ""
        lines.append(f"| [{d['jour']}]({SITE}/binance-liquidations/{d['jour']}){note} | {usd(d['total'])} | "
                     f"{usd(d['long'])} | {usd(d['short'])} | {d['nombre']:,} |")
    lines += ["", f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC._"]
    return "\n".join(lines)


def write_readme(days: list[dict]) -> None:
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    a, b = text.index(START) + len(START), text.index(END)
    readme.write_text(text[:a] + "\n" + section(days) + "\n" + text[b:], encoding="utf-8")


def write_site(days: list[dict]) -> None:
    """docs/index.html, served by GitHub Pages: the same numbers as a web page."""
    import html
    e = html.escape
    last = days[-1]
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / ".nojekyll").write_text("", encoding="utf-8")
    rows = []
    for i, c in enumerate(last["contrats"][:25], 1):
        s = c["s"]
        if s.endswith("USDT"):
            name = (f'<a href="{SITE}/binance-liquidations/{s}">{e(s)}</a>'
                    f'<span class="more"> · <a href="{SITE}/binance-open-interest/{s}">open interest</a>'
                    f' · <a href="{SITE}/binance-long-short-ratio/{s}">long/short</a></span>')
        else:
            name = e(s)
        rows.append(f"<tr><td>{i}</td><td>{name}</td><td>{usd(c['long'] + c['short'])}</td>"
                    f"<td>{usd(c['long'])}</td><td>{usd(c['short'])}</td><td>{c['n']:,}</td></tr>")
    big = "".join(f"<li>{usd(x['v'])} {e(x['sens'])} on {e(x['s'])} at {x['prix']:g}, {utc(x['t'])[11:]} UTC</li>"
                  for x in last.get("plus_grosses", [])[:10])
    totals = []
    for d in reversed(days[-60:]):
        part = " (partial)" if d["couvert_depuis"] > calendar.timegm(time.strptime(d["jour"], "%Y-%m-%d")) * 1000 else ""
        totals.append(f'<tr><td><a href="{SITE}/binance-liquidations/{d["jour"]}">{d["jour"]}</a>{part}</td>'
                      f"<td>{usd(d['total'])}</td><td>{usd(d['long'])}</td><td>{usd(d['short'])}</td><td>{d['nombre']:,}</td></tr>")
    longs = last["long"] / last["total"] * 100 if last["total"] else 0
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Binance Futures Liquidations by Day — {last['jour']}</title>
<meta name="description" content="Binance USDⓈ-M futures liquidations on {last['jour']}: {usd(last['total'])}, {longs:.0f}% longs. Most liquidated contracts, largest liquidations and daily totals, updated every day.">
<link rel="canonical" href="https://axeautomate1-ui.github.io/binance-futures-liquidations-daily/">
<style>
:root{{--ink:#17201c;--soft:#5b6862;--line:#dfe5e1;--bg:#f7f9f8;--accent:#1f6b4f}}
@media (prefers-color-scheme:dark){{:root{{--ink:#e6ece9;--soft:#9aa8a1;--line:#2c3631;--bg:#121816;--accent:#6fcf9f}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,Segoe UI,sans-serif}}
main{{max-width:880px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-size:28px;line-height:1.2;margin:0 0 10px}} h2{{font-size:20px;margin:34px 0 8px}}
a{{color:var(--accent)}} .lead{{font-size:18px}} .soft,.more{{color:var(--soft);font-size:14px}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}}
th:first-child,td:first-child,.top th:nth-child(2),.top td:nth-child(2){{text-align:left}} th{{font-size:13px;color:var(--soft);font-weight:600}}
</style>
</head>
<body>
<main>
<h1>Binance futures liquidations, {last['jour']}</h1>
<p class="lead"><strong>{usd(last['total'])}</strong> of Binance USDⓈ-M futures positions were liquidated on {last['jour']} (UTC),
across {last['nombre']:,} liquidation orders: {usd(last['long'])} of longs ({longs:.0f}%) and {usd(last['short'])} of shorts.</p>
<p class="soft">Live, last 24 hours: <a href="{SITE}/binance-liquidations">Binance liquidations now</a> ·
<a href="{SITE}/binance-liquidation-heatmap">liquidation heatmap</a> ·
<a href="{SITE}/binance-open-interest">open interest</a> · <a href="{SITE}/binance-long-short-ratio">long/short ratio</a> ·
<a href="{SITE}/binance-funding-rates">funding rates</a></p>

<h2>Most liquidated contracts, {last['jour']}</h2>
<div class="wrap"><table class="top">
<thead><tr><th>#</th><th>Contract</th><th>Liquidated</th><th>Longs</th><th>Shorts</th><th>Orders</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>

<h2>Largest single liquidations</h2>
<ul>{big}</ul>

<h2>Daily totals</h2>
<div class="wrap"><table>
<thead><tr><th>Date (UTC)</th><th>Liquidated</th><th>Longs</th><th>Shorts</th><th>Orders</th></tr></thead>
<tbody>{"".join(totals)}</tbody></table></div>

<h2>Where the numbers come from</h2>
<p>Recorded from Binance's public liquidation stream (<code>forceOrder</code>) by <a href="{SITE}/">PerpGuard</a>. Binance publishes
at most one liquidation order per contract per second, so every figure is a lower bound. CSV and JSON:
<a href="https://github.com/axeautomate1-ui/binance-futures-liquidations-daily">github.com/axeautomate1-ui/binance-futures-liquidations-daily</a>
(CC BY 4.0).</p>

<h2>Not being in tomorrow's table</h2>
<p>Binance liquidates on the mark price and keeps the margin left in the position. Check your own liquidation price with the
<a href="{SITE}/binance-liquidation-calculator">liquidation calculator</a>. <a href="{SITE}/binance-auto-add-margin">PerpGuard</a>
moves free margin from your Futures wallet into a position close to liquidation, or closes part of it, before Binance does,
from an API key that can never withdraw. 7 days free, on Telegram (<a href="{SITE}/go/binance">@PerpGuard_Bot</a>) or
<a href="{SITE}/account">in the browser, no Telegram needed</a>.</p>
<p class="soft">Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC. Not affiliated with Binance.</p>
</main>
</body>
</html>
"""
    (docs / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    n = fetch()
    days = load()
    if days:
        write_csv(days)
        write_readme(days)
        write_site(days)
    print(f"{n} new day(s), {len(days)} in total")
