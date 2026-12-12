#!/usr/bin/env python3
"""Trade journal statistics.

Reads a CSV of trades and prints the numbers the research log uses:
win rate, expectancy in R, profit factor, drawdown in R, and the
break-even win rate implied by the average win and loss.

Usage:
    python tools/analysis.py examples/sample_trades_FAKE.csv

CSV columns (header required):
    date     : any text, kept for reference (YYYY-MM-DD recommended)
    side     : long or short
    r_result : result of the trade in R (a 2R winner is 2, a full stop is -1)
    note     : optional free text

R means risk units: 1R is the amount you risked on the trade.
"""
import csv
import sys
from statistics import mean


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                r = float(row["r_result"])
            except (KeyError, ValueError):
                sys.exit(f"Row {i}: r_result missing or not a number: {row}")
            side = (row.get("side") or "").strip().lower()
            if side not in ("long", "short"):
                sys.exit(f"Row {i}: side must be long or short, got {side!r}")
            rows.append({"date": row.get("date", ""), "side": side, "r": r})
    if not rows:
        sys.exit("No trades found.")
    return rows


def stats(rs):
    wins = [r for r in rs if r > 0]
    losses = [r for r in rs if r < 0]
    gross_win = sum(wins)
    gross_loss = -sum(losses)
    pf = gross_win / gross_loss if gross_loss else float("inf")
    avg_win = mean(wins) if wins else 0.0
    avg_loss = -mean(losses) if losses else 0.0
    be = avg_loss / (avg_win + avg_loss) if (avg_win + avg_loss) else float("nan")
    equity = peak = max_dd = 0.0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        max_dd = max(max_dd, peak - equity)
    return {
        "trades": len(rs),
        "win_rate": len(wins) / len(rs),
        "avg_win_R": avg_win,
        "avg_loss_R": avg_loss,
        "expectancy_R": mean(rs),
        "total_R": sum(rs),
        "profit_factor": pf,
        "max_drawdown_R": max_dd,
        "breakeven_win_rate": be,
    }


def show(title, rs):
    if not rs:
        print(f"{title}: no trades\n")
        return
    s = stats(rs)
    print(title)
    print(f"  trades              {s['trades']}")
    print(f"  win rate            {s['win_rate']:.1%}")
    print(f"  average win / loss  {s['avg_win_R']:.2f}R / {s['avg_loss_R']:.2f}R")
    print(f"  break-even win rate {s['breakeven_win_rate']:.1%}")
    print(f"  expectancy          {s['expectancy_R']:+.3f}R per trade")
    print(f"  total               {s['total_R']:+.2f}R")
    print(f"  profit factor       {s['profit_factor']:.2f}")
    print(f"  max drawdown        {s['max_drawdown_R']:.2f}R\n")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    rows = load(sys.argv[1])
    show("ALL TRADES", [t["r"] for t in rows])
    show("LONGS", [t["r"] for t in rows if t["side"] == "long"])
    show("SHORTS", [t["r"] for t in rows if t["side"] == "short"])
    if len(rows) < 40:
        print(f"Warning: only {len(rows)} trades. The research log used a 40-trade "
              "minimum gate. Treat these numbers as noise, not evidence.")
    half = len(rows) // 2
    a, b = stats([t["r"] for t in rows[:half]]), stats([t["r"] for t in rows[half:]])
    print(f"Halves (both should be positive): {a['total_R']:+.2f}R then {b['total_R']:+.2f}R")


if __name__ == "__main__":
    main()
