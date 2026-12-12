# Backtest Honesty Checklist

A one-page checklist from the rules used in this repo's research log. Free to copy.
Research only. Not financial advice.

## Before you run anything
- [ ] Write the rule down in full, with the exact entry, exit, stop and size.
- [ ] Write the pass/fail gates down (trade count, profit factor, expectancy, drawdown, both halves positive, still positive at double costs).
- [ ] Decide which data is development data and which is a sealed test period. Do not look at the sealed period yet.

## While you run it
- [ ] Include spread, slippage and commission. If you don't know the cost, say so in the result.
- [ ] No lookahead: a signal on today's close cannot trade at today's open.
- [ ] Count every version you try. More tries means more chance that a good result is luck.

## When you read the result
- [ ] Did it pass every gate you wrote down? If not, the version is dead. Do not tweak and re-run on the same data.
- [ ] Split by long and short. If only one side makes money, you may have found a bull market, not an edge.
- [ ] Check whether one trade makes the whole profit. If so, the result is fragile.
- [ ] Check both halves of the sample. A strategy that only works in one half is not stable.
- [ ] Stress the costs: double them. If the edge disappears, it was too thin.

## Sealed test
- [ ] Open the sealed period once, and only for a version that already passed development.
- [ ] Whatever it shows, write it down. You cannot use that period for another idea.

## Be honest
- [ ] "Technical pass, economic fail" is a valid result. Write it down.
- [ ] Do not trade real money on a strategy that failed its own gates.

Script to compute the numbers: `tools/analysis.py`.
