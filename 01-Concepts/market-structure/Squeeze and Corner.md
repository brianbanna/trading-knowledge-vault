---
aliases: [corner, squeeze, short squeeze, market corner]
tags:
  - "#risk"
date-added: "2026-11-27"
---

# Squeeze and Corner

## Definition

A squeeze happens when shorts must deliver or buy back and the deliverable supply is too small, so the prompt price jumps above later months. A corner is a squeeze built on purpose: a long futures position larger than deliverable supply, plus control of that supply, so the shorts can only close at the price the long sets.

## Why it matters

A squeeze shows first in the front spread, not the flat price. A desk short the prompt with no access to the commodity can face a loss with no ceiling, while a house holding the physical can earn the whole spread. Exchanges keep emergency powers (higher margins, position limits, liquidation only, cancelled trades), so a corner is also a bet that the rulebook will not change mid position.

## Concrete example with real numbers

Village version: 10 apples can be delivered in the village. A buyer goes long contracts for 15 and buys 8 of the apples. Shorts owe 15 apples and only 2 are for sale, so they pay whatever the buyer asks to close.

The collateral check from the Hunt silver lesson: a long holds 160 oz bought with a 3,000 $ loan that a bank caps at 60% of the metal's value. Silver falls from 50 to 40 $/oz, so the metal is worth 160 × 40 = 6,400 $ and the bank allows 0.6 × 6,400 = 3,840 $. The loan of 3,000 is still covered, so no call, with 840 $ of room. At about 31 $/oz the room is gone, and every further fall forces a sale into a falling market.

## Key mechanics and formulas

- Corner condition: long open interest at expiry > deliverable supply that shorts can still buy.
- Signal: prompt spread (cash over next month, or LME cash over 3M) widening far beyond carry, falling warehouse stocks, rising cancelled warrants.
- Collateral room = LTV × position value − loan; when it turns negative the bank calls the loan.
- Why corners fail: the exchange changes the rules, high prices pull in supply nobody counted (scrap, other origins), and financing against the cornered asset is wrong way risk.

| Case | Year | Outcome |
|---|---|---|
| Onions, Chicago | 1955 | Led to the Onion Futures Act of 1958, which still bans onion futures |
| Hunt brothers, silver | 1979 to 1980 | Broken by liquidation only rules, scrap and margin calls |
| Ferruzzi, soybeans | 1989 | CBOT emergency order forced the position down |
| Sumitomo, copper | 1996 | Losses of about 2.6bn $ when the position unwound |
| Armajaro, cocoa | 2010 | Took delivery of about 240,000 t at a July expiry |
| LME nickel | 2022 | The exchange cancelled a day of trades |

## Prerequisites

- [[Backwardation]]
- [[Margin]]
- [[Position Limit]]

## Related concepts

- [[Backwardation Squeeze]]
- [[Cash to 3 Month Spread]]
- [[Cancelled Warrants]]
- [[Hunt Brothers Silver Corner 1980]]
- [[Sources of Trading House Edge]]: holders of the physical capture a squeeze.

## Common misconceptions

- "A corner is just a large long." It needs control of deliverable supply as well.
- "Paper can always be closed by rolling." In a corner the shorts cannot roll out of delivery at a fair price, and under liquidation only rules nobody can add.
- "Exchange rules are fixed." Exchanges have changed them mid position, in 1980 and again in 2022.

## Sources

- Elective of 22 October 2026 (lesson 11.4).
- Market history for each case in the table.
