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


if __name__ == "__main__":
    n = fetch()
    days = load()
    if days:
        write_csv(days)
        write_readme(days)
    print(f"{n} new day(s), {len(days)} in total")
