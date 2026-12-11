---
aliases: [position sizing, sizing off the stop, risk budget sizing, R multiple]
tags:
  - "#risk"
date-added: "2026-12-11"
---

# Position Sizing

## Definition
Position sizing sets how many lots a trade carries so that hitting the exit costs a fixed amount, the risk budget. The stop is chosen first, where the thesis is broken, and the size follows from it: lots = risk budget ÷ (distance to stop × units per lot). The planned loss at the stop is 1R, and every result is then measured in R.

## Why it matters
A physical desk hedges most of its flow and keeps a few deliberate views on top. Sizing is what keeps a view a view: its worst case is chosen before entry, so the toll earned on the hedged book survives a wrong call. Measuring results in R lets a desk compare a crude spread and a freight FFA on the same scale and judge the process rather than the dollar amount.

## Concrete example with real numbers
- Risk budget 25,000 $. Sell WTI Jan/Feb at 1.41 $/bbl, stop 1.91, target 0.60.
- Distance to stop 0.50 $/bbl, so 1 lot of 1,000 bbl risks 500 $. Size = 25,000 ÷ 500 = 50 lots.
- Target hit: 0.81 × 50,000 bbl = 40,500 $ = +1.62R.
- Gap case: a TTF long at 85.83 with a stop near 79.50 settled through it at 74.51 after a 7.10% fall (7 December 2026), a loss of 1.79R instead of 1R. TTF settled 79.44 the next day.
- Fix in a wild market: assume the stop can be jumped by 2 times its distance and size as if the stop were 1.00 away: 25 lots instead of 50.

## Key mechanics and formulas
- Lots = risk budget ÷ (stop distance × units per lot).
- R multiple = P&L ÷ planned loss at the stop.
- Trade where the information sits: a view on stocks is a spread trade, not a flat price trade.
- A stop is a level, not a guarantee. When realised volatility is extreme, size off a wider effective stop, or buy an option.
- A bought put is a floor a gap cannot break: loss = entry − strike + premium, whatever the fall. The premium is paid in every scenario, used or not.

## Prerequisites
- [[Stop Loss]]
- [[Time Spread]]
- [[Volatility]]

## Related concepts
- [[Gap Risk]]
- [[Put Option]]
- [[Value at Risk]]
- [[Position Limit]]
- [[Daily Loss Limit]]

## Common misconceptions
- "Pick the size, then the stop." The stop comes from the thesis; the size comes from the stop.
- "The stop caps my loss." Only if the market trades through it; a gap fills below it.
- "An unused put cost nothing." Its premium is a sure cost; it buys the floor.
- "A level move hurts a spread." Only the part of the move the 2 legs do not share counts.

## Sources
Market data from the daily market news note of 9 December 2026 (settles of 8 December 2026); general desk practice.
