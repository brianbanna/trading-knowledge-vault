---
aliases: [pricing window, formula pricing, average pricing, BL pricing]
tags:
  - "#physical-trading/contracts"
  - "#energy/crude"
date-added: "2026-11-27"
---

# Average Price Settlement

## Definition

Physical cargoes are rarely priced at 1 fixed number. A contract sets a formula: a benchmark averaged over a pricing window (for example 5 days around the bill of lading date, or the whole delivery month) plus a differential. A trader who buys on 1 formula and sells on another is exposed to the benchmark between the 2 windows. The desk hedges the shared benchmark and keeps the differential.

## Why it matters

The margin a house locks is the gap between 2 differentials, plus whatever the windows do to each other. Unhedged, a cargo worth a 1.50 $/bbl margin can lose 4 $/bbl to a benchmark move between the purchase window and the sale window. Hedging each pricing day as it fixes turns the cargo into a differential trade.

## Concrete example with real numbers

Buy 1m bbl priced on the 5 day Brent average around loading, plus 0.50. Sell to a refiner on the delivery month average, plus 2.00. The locked differential is 1.50 $/bbl.

- Purchase window averages 90; sale month averages 86.
- Unhedged: 1.50 + 86 − 90 = −2.50 $/bbl, −2.5m $ on the cargo.
- Hedged: sell 200,000 bbl of Brent futures on each purchase pricing day (average 90), buy them back as the sale days fix (average 86). The paper gains 4 $/bbl, the physical loses 4, and the cargo keeps 1.50, or 1.5m $.
- What is left: the grade versus Brent, freight, and timing if a delay moves the window.
- Cash: while the paper is open, a rising Brent means daily variation margin on the short, paid before the cargo is sold. Houses fund it from credit lines.

## Key mechanics and formulas

- Locked gross = differential spread + (sale window average − purchase window average) × open fraction.
- Hedge each pricing day the day it fixes: sell 1/n of the volume per fixing day of the purchase window, buy back 1/n per fixing day of the sale window.
- Leaving part open (for example 20% of the volume) is a deliberate view, sized like any other.
- In contango the deferred sale window prices above the purchase window, so a hedged cargo also earns the time spread.
- Matched buyback (on the fixing days) versus lazy buyback (all at once later): the lazy one reopens flat price exposure.

## Prerequisites

- [[Hedging]]
- [[Dated Brent]]
- [[Basis]]

## Related concepts

- [[Three Transformations]]
- [[FFA Settlement and Rolls]]: the same averaging on paper freight.
- [[Margin]]
- [[Hedge Ratio]]
- [[2020 Floating Storage]]

## Common misconceptions

- "A hedged cargo has no cash risk." It has margin calls on the paper before the physical pays.
- "Hedge the whole cargo on the day of the deal." The exposure only exists as each pricing day fixes; hedging ahead of it creates a position.
- "The differential is the profit." It is the profit only if the 2 windows are hedged.

## Sources

- Worked structure from the electives of 19 to 21 October 2026 (course 1, links to courses 3 and 12).
- Trafigura, Commodities Demystified, on hedging and margin funding (pages to cite at lesson 3.5).
