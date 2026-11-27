---
aliases: [FFA settlement, FFA roll, monthly average settlement]
tags:
  - "#freight/ffa"
date-added: "2026-11-27"
---

# FFA Settlement and Rolls

## Definition

A standard dry bulk FFA month settles against the average of every published Baltic index day in that month; a quarter averages its 3 months and a calendar year its 12. No ship is delivered. Convergence to the physical market is written into the contract: the settlement price is the physical index itself, averaged.

## Why it matters

Averaging changes how a position behaves inside its month. Each published day locks part of the settlement, so the front month gets less sensitive to the spot rate as the month runs. The risk moves from delivery, as in a crude future, to index quality and basis. Rolling means closing the expiring month and opening the next, and since freight cannot be stored there is no carry arbitrage tying the 2 months together.

## Concrete example with real numbers

A Capesize month has 20 index days. After day 15 the 15 published days average 18,000 $/day, and the market expects 26,000 for the last 5.

- Expected settlement = (15 × 18,000 + 5 × 26,000) / 20 = 20,000 $/day.
- Spot jumps and the last 5 days reprice to 30,000: (15 × 18,000 + 5 × 30,000) / 20 = 21,000.
- Spot moved 4,000; the FFA moved 1,000. Only 25% of the month is still open, so only 25% of a spot move reaches the price.

## Key mechanics and formulas

- Settlement = average of all index days in the period. Expected settlement = (locked days × locked average + open days × expected rate) / total days.
- Sensitivity to spot = open days / total days, falling to 0 at the end of the month.
- Payoff = (settlement − contract price) × quantity, in $/day for time charter routes such as the 5TC, in $/t for voyage routes.
- Clearing: SGX and EEX clear most FFAs with daily variation margin, so a correct hedge can still need cash before settlement.
- Roll: close month M, open M+1. The roll is priced by expectations of 2 different months, not by storage cost, so the front of an FFA curve can sit far above or below the next month.
- Read open interest by contract month to see where liquidity sits before rolling.

## Prerequisites

- [[Forward Freight Agreement]]
- [[Baltic Exchange and the Dry Indices]]

## Related concepts

- [[FFA Curve]]
- [[Average Price Settlement]]: the same averaging logic in physical pricing.
- [[Roll Yield]]: for storable futures the roll is tied by carry; for freight it is not.
- [[Open Interest]]
- [[Freight Basis Risk]]

## Common misconceptions

- "An FFA settles on the last few days." Standard dry bulk months use every index day of the month; some older routes used shorter windows.
- "An FFA trading in its own month moves 1 for 1 with spot." Only the open share of the month moves.
- "Rolling an FFA is like rolling a crude future." There is no delivery and no storage arbitrage between the months.

## Sources

- Worked numbers from the elective of 22 October 2026 (lesson 6.7).
- Baltic Exchange, FFA settlement guidance; SGX and EEX freight contract specifications.
