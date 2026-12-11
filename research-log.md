# Bitcoin and gold research log

Logged 5 December 2026. Research only, not a live bot. No live orders were sent.

## How the tests were run
Every version was written down before the code ran. Costs were included. A failed gate killed the version. Numbers were not changed after the result. A sealed period was only opened after a development pass, and only once. That is why most versions below are failures. A failure that is recorded is the work.

## 1. Bitcoin: closed
Market: BTCUSDT. Development data ran through 30 November 2025. The locked year was December 2025 through November 2026. It was opened once, for v4.1 only, and cannot be used again.

| Version | Idea | What happened |
|---|---|---|
| v1, 15m and 5m | Intraday signals | No edge after costs. Killed |
| v2.0 | Daily trend, one entry per trend | 58 trades, +12.54R. Failed the trade-count gate. Killed |
| v2.1 | Same trend, re-enter after a stop | 116 trades. Gates passed on development data. Edge was the first entries, not the re-entries. Not taken to the locked year |
| v3.0 | Long only, 200-day average, spot rules | Sat out 2022, then lost to buy-and-hold in 2025. Killed |
| v4.0 | Long spot, short perpetual, collect funding. 75/25, band 2x to 5x | Gates passed. One bar in March 2020 came within about 3% of liquidation. Not tradable |
| v4.1 | Same carry. 50/50, band 0.75x to 1.5x | Passed development and the locked year. +1.45% on the new year. Too small to run |

### v2.1 (development only, Jan 2020 to Nov 2025)
Looked like a pass and was still rejected. Re-entries added trades and almost no profit. Shorts lost money. Three winning trades were larger than the whole net result. Under double costs, expectancy fell to 0.0999R, just under the 0.10R line. The locked year was never opened for this version.

| Metric | Result |
|---|---|
| Trades | 116 (58 first entries, 58 re-entries) |
| Net | +$1,373 (+13.7%), +13.70R after funding |
| Profit factor / expectancy | 1.35 / +0.12R |
| Max drawdown | 6.4% |
| Halves | +10.37R then +3.33R |
| First entries | 58 trades, +12.54R, expectancy +0.22R |
| Re-entries | 58 trades, +1.16R, expectancy +0.02R |
| Longs / shorts | +17.02R on 79 longs, -3.32R on 37 shorts |
| By year (net R) | 2020 +12.45, 2021 -2.86, 2022 +0.61, 2023 -0.05, 2024 +7.52, 2025 -3.96 |

Verdict: technical pass, economic fail. The re-entry rule was written because v2.0 had too few trades. A pass shaped by an earlier failure is weak evidence.

### v3.0 (long-only 200-day filter)
Spot rules on perpetual prices, no funding, no shorts. Window from the 18 July 2020 close to 30 November 2025. Buy-and-hold over the same window made +883.6%. The strategy made +622.5% with a 64% drawdown, against 77% for buy-and-hold. It failed because 2025 was -17.3% for the strategy and only -3.5% for buy-and-hold. Sitting out 2022 (0% versus -64%) was almost the whole case for it. 26 round trips. Killed. Locked year stayed sealed.

### v4.1 (the only Bitcoin test allowed onto new data)
Long spot Bitcoin, short the same amount on the perpetual, so price moves cancel and the book collects funding. Half the account backs the short. Leverage is pulled back inside 0.75x to 1.5x. v4.0 had used 75% of equity on the short and a 2x to 5x band. On 13 March 2020 that book reached about 28.8x inside one 15-minute bar and finished about 3% from liquidation. v4.1 was the fix, chosen after seeing that bar, so the development pass counts for less than a fresh idea.

Development, 2020-01-01 through 2025-11-30, start $10,000:

| Metric | Result |
|---|---|
| Net | +$4,609 (+46.1%) |
| Max drawdown | 2.93% |
| Worst year | +1.92% in 2022. No year under -5% |
| Halves | +$2,906 then +$1,703 |
| Double fees and slippage | +$4,380 |
| Where it came from | Funding +$4,887. Costs -$192. Price -$86 |
| Years | 2020 +8.8%, 2021 +16.6%, 2022 +1.9%, 2023 +4.0%, 2024 +6.4%, 2025 to Nov +2.2% |
| Rebalances / liquidations | 77 rebalances. 0 liquidations at 0.40%, 0.50% and 1.00% maintenance |
| Worst bar | 13 Mar 2020. Leverage 1.81x. About 55% of margin left. v4.0 on this bar was 28.8x |

Locked year, a fresh $10,000 from 2025-12-01 through 2026-11-30, run once:

| Metric | Result |
|---|---|
| Net | +$145 (+1.45%) |
| Max drawdown | 0.28% |
| Years | Dec 2025 +0.11%. Jan to Nov 2026 +1.34% |
| Halves, split 1 Jun 2026 | +$21 then +$124 |
| Double fees and slippage | +$111 |
| Where it came from | Funding +$179. Costs -$34. Price +$0.13 |
| Months that lost | February, March and April 2026 |
| Rebalances / liquidations | 9 rebalances. 0 liquidations. Worst distance to a wipeout about 63% |

Verdict: the hedge is real and the payoff has dried up. Funding paid roughly 9 to 17% in 2020 to 2021, 2 to 6% in 2022 to 2025, and 1.45% on the year the model had never seen. Bitcoin research stopped. That year cannot test another idea.

## 2. Gold: closed
Market: XAUUSD CFD (retail broker). Contract size 100 ounces, so 0.01 lot is 1 ounce. Commission $0. Overnight financing modelled as $0. Spread came from the exported daily file, or 18 points when that field was 0, plus 2 points of slippage on each side. A double-cost test doubled the spread and the slippage. Starting equity in both tests: $10,000.

Data: daily bars from 1 April 2020 through 30 November 2025. The file also contains later bars, but those had already been opened in earlier work, so they were not used. There is no clean historical holdout left on this export.

### v1.1: 50-day / 200-day cross
Enter when the 50-day average crosses the 200-day. Re-enter after a stop-out while that same trend is still on. Initial stop 2 x ATR(14), then breakeven and a trail. Risk 1% of equity. Maximum hold 40 trading days. Skip a day whose range is bigger than 2.5 x ATR. One position. v1.0 was never run: a cross-only rule could not reach 40 trades, so the re-entry was added before any result existed.

| Gate | Result | |
|---|---|---|
| At least 40 trades | 73 | Pass |
| Net profit above 0 | +$12.20 | Pass, barely |
| Profit factor at least 1.3 | 1.005 | Fail |
| Expectancy at least 0.10R | -0.011R | Fail |
| Max drawdown at most 20% | 9.8% | Pass |
| Both halves positive | -$271 then +$283 | Fail |
| Still positive if costs are doubled | -$4.23 | Fail |

Longs: 39 trades, +$705. Shorts: 34 trades, -$693. First crosses: 10 trades, +$73. Re-entries: 63 trades, -$60. Killed. Not patched.

### v2.0: 20-day breakout
A different family, not a tweak of v1.1. Buy a close above the prior 20 daily highs. Sell short a close below the prior 20 daily lows. Exit on a 10-day break the other way, or a frozen 2 x ATR(20) stop. Risk 1%. No pyramid, no skip-after-a-winner, no moving average.

| Gate | Result | |
|---|---|---|
| At least 40 trades | 46 | Pass |
| Net profit above 0 | +$57.26 | Pass, barely |
| Profit factor at least 1.3 | 1.03 | Fail |
| Expectancy at least 0.10R | +0.02R | Fail |
| Max drawdown at most 20% | 9.8% | Pass |
| Both halves positive | -$439 then +$497 | Fail |
| Still positive if costs are doubled | +$46.59 | Pass |

Longs: 24 trades, +$960, +0.56R. Shorts: 22 trades, -$903, -0.56R. One long (28 Aug to 27 Oct 2025) made +$565, larger than the whole +$57 result. Nine signals were skipped because 0.01 lot risked more than 1% of $10,000. Daily gold is too big for that account size. Killed.

### What the two gold tests agree on
Longs made the money. Shorts gave it back. The same split showed up in a moving-average cross and in a breakout, so it is the bull market, not a secret in one indicator. Dropping the shorts after seeing that would be fitting the test. It was not done. A third indicator on this same file was refused. Another pass there would be a weaker kind of evidence, not a new discovery.

## 3. Decision

| Project | Status | Why |
|---|---|---|
| Bitcoin intraday and daily trend | Closed | No edge that survived the gates without being carved out of an earlier failure |
| Bitcoin cash-and-carry | Closed for live use | Real structure. +1.45% on the only clean year. Not worth the short |
| Gold long and short | Closed | Two families. Both finished within a few dozen dollars of flat. Shorts cancelled longs |

### What this does not mean
- It does not mean every trading rule in the world fails. It means these rules, on these files, did not clear a bar that was set in advance.
- It does not mean the work was wasted. The usual tuition is a loss. This tuition was time.
- A bot would not have fixed it. A bot repeats a rule. These rules had nothing repeatable to pay for the spread.

### Left undone on purpose
- No third gold version on 2020 to 2025.
- No long-only gold rewrite after seeing that shorts lost.
- No retune of the 40-day time stop to catch the 2025 rally.
- No robot or agent on a failed spec.

Research log only. Not financial advice. Most of the versions failed. That is the result.
