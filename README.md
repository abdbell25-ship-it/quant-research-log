# Bitcoin and Gold Quant Research Log

A documented record of two research projects (BTCUSDT and XAUUSD) where **almost every strategy failed on purpose-built gates**, and the failures were recorded instead of tuned away.

**Research only. No live bot. No live orders. Not financial advice.**

## What this repo shows
- Pre-registration: every version was written down before any code ran.
- Costs always included, plus a double-cost stress test.
- Hard pass/fail gates (trade count, profit factor, expectancy, drawdown, both halves positive, survives double costs).
- A failed gate kills the version. No retuning on the same data.
- A sealed test year, opened once and only after a development pass.
- Honest verdicts: "technical pass, economic fail" is a valid result.

## Results at a glance

| Market | Version | Idea | Result |
|---|---|---|---|
| BTC | v1 (15m, 5m) | Intraday signals | No edge after costs. Killed |
| BTC | v2.0 | Daily trend | 58 trades. Failed trade-count gate. Killed |
| BTC | v2.1 | Daily trend + re-entry | Gates passed on dev data, but the edge was first entries only. Shorts lost. Not taken to the sealed year |
| BTC | v3.0 | Long-only 200-day filter | Lost to buy-and-hold in 2025. Killed |
| BTC | v4.0 | Cash-and-carry 75/25 | Passed, but came within about 3% of liquidation on one bar. Not tradable |
| BTC | v4.1 | Cash-and-carry 50/50 | Passed dev and the sealed year (+1.45%, max drawdown 0.28%). Funding too small to run |
| XAU | v1.1 | 50/200 cross + re-entry (daily) | +$12. Failed PF, expectancy, halves, double cost |
| XAU | v2.0 | Donchian 20/10 (daily) | +$57. Failed PF, expectancy, halves |

Both gold tests agree: longs made money and shorts gave it back. That is the bull market, not an edge. Dropping the shorts after seeing that would be fitting the test, so it was not done.

## Final verdict
No edge survived the gates without being carved out of an earlier failure. Bitcoin carry is a real structure but pays too little. Gold long-and-short is closed. Both projects are closed. A new idea needs a written spec first and new data.

## Files
- `research-log.md` : the full log
- `docs/Backtest_Honesty_Checklist.md` : a free one-page checklist for testing a trading idea honestly
- `tools/analysis.py` : reads a CSV of trades and prints win rate, expectancy (R), profit factor and drawdown
- `examples/sample_trades_FAKE.csv` : made-up sample rows, only to show the format
- `docs/Final_Verdict_and_Plan.pdf` : one-page verdict and plan

Raw price data, API keys and broker account details are not included.

## Try the analysis script
```
python tools/analysis.py examples/sample_trades_FAKE.csv
```
The sample file is fake. With fewer than 40 trades the script warns that the result is noise, matching the trade-count gate in the log.
