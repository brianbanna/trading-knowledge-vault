---
aliases: [hedge ratio, proxy hedge, cross hedge, minimum variance hedge]
tags:
  - "#risk"
  - "#freight/ffa"
date-added: "2026-11-27"
---

# Hedge Ratio

## Definition

The hedge ratio is the quantity of hedge instrument held per unit of physical exposure. When the exposure has its own liquid contract the ratio is about 1. When it does not, a desk hedges with the closest liquid contract, a proxy, and sizes it by how much the exposure moves for each 1 unit move in the proxy. What the ratio cannot remove is basis risk.

## Why it matters

Most physical exposures do not match a listed contract: a freight voyage off the Baltic routes, a crude grade with no futures, a product at a different port. The hedge ratio decides whether the hedge protects the book or adds a second position. Too small leaves flat price risk open; too large turns the hedge into a view on the proxy.

## Concrete example with real numbers

A trader must fix a VLCC Brazil to China next month, 270,000 t, and fears freight rises. No liquid FFA exists on that route.

1. Closest liquid route: TD3C (Gulf to China VLCC). Same ship size and destination, and ships move between the 2, so rates follow each other.
2. History: when TD3C moves 1 $/t, the Brazil route moves about 1.3 $/t (longer voyage).
3. Size: 1.3 × 270,000 = 351,000 t of TD3C, bought, since the trader will pay freight.
4. Outcome: TD3C rises 4 $/t but Brazil rises 4.5 instead of 5.2.
   - Physical cost: +4.5 × 270,000 = 1,215,000 $
   - FFA gain: +4 × 351,000 = 1,404,000 $
   - Net +189,000 $. If both routes fall instead, the same basis can produce a loss. The direction of basis is not chosen.

## Key mechanics and formulas

- Direction first: pay freight (or be short the physical), buy the hedge; receive freight (or be long the physical), sell it.
- Regression ratio: h = Δexposure / Δproxy, estimated on history.
- Minimum variance ratio: h* = ρ × σ_exposure / σ_proxy, where ρ is the correlation of the 2 price changes. Residual variance = σ_exposure² × (1 − ρ²).
- Hedge size = h × physical quantity.
- The ratio drifts with route length, fleet positioning and seasons, so it is re estimated, not set once.
- When no proxy is good enough: fix the physical early, or stay unhedged and size the position small.

## Prerequisites

- [[Hedging]]
- [[Basis Risk]]
- [[Forward Freight Agreement]]
- [[Correlation]]

## Related concepts

- [[Freight Basis Risk]]
- [[Baltic Route Codes]]
- [[Worldscale]]
- [[Delta]]: the option version of a hedge ratio.
- [[Average Price Settlement]]

## Common misconceptions

- "A proxy hedge with the right ratio is a perfect hedge." It leaves basis, which can go either way.
- "Correlation of levels is enough." The ratio needs co movement of changes; 2 trending prices can be correlated in levels and useless as hedges.
- "Hedge ratio and delta are the same thing." Delta is the ratio for an option position; a desk's hedge ratio covers a physical exposure.

## Sources

- Worked numbers from the lesson of 19 November 2026 (lesson 3.7).
- Ederington, The Hedging Performance of the New Futures Markets, Journal of Finance, 1979.
