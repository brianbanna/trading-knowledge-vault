---
aliases: [worldscale, WS, flat rate, WS100]
tags:
  - "#freight/wet"
date-added: "2026-11-27"
---

# Worldscale

## Definition

Worldscale is the unit tanker freight is quoted in. Each year the Worldscale Association publishes a flat rate in $/t for almost any port pair: WS100 on that route. The market then fixes ships as a percentage of the flat rate, WS120 or WS70. Freight in $/t = WS points / 100 × flat rate. Each route has its own flat rate, fixed for the year, so WS100 is a different $/t number on every route.

## Why it matters

Worldscale is a ruler, not a price. It lets brokers compare tanker markets across routes of different length on 1 scale, and the Baltic tanker routes (TD for crude, TC for products) are published in WS points, so tanker FFAs settle on it. A desk that reads WS without the flat rate cannot tell what a fixture costs. Dry bulk does not use it: it is quoted directly in $/t or $/day.

## Concrete example with real numbers

- Flat rate 15 $/t, fixture at WS140: 1.40 × 15 = 21 $/t.
- A hot market at WS150 on a route whose flat rate is 20 $/t pays 30 $/t; a cold one at WS70 pays 14 $/t.
- Across years the WS level misleads: when the flat rate resets each January, the same $/t freight prints at a different WS number. Compare in $/t.
- Market history: TD3C (Gulf to China VLCC) hit about WS230 on 16 March 2020 during the floating storage rush and fell to about WS31.5 by 10 September 2020 (S&P Global Platts), an 86% drop on the same ruler.

## Key mechanics and formulas

- Freight ($/t) = WS / 100 × flat rate ($/t).
- Flat rates are published once a year for a standard tanker on a round voyage and include fixed port costs and bunker assumptions; they are not a market forecast.
- 3 layers: Worldscale is the ruler, the Baltic index is the daily market level measured with it, the FFA is paper on the future average of that index.
- Thousands of port pairs have a flat rate, but only a few dozen routes have a Baltic index, so every voyage can be priced in WS while only some can be hedged directly. The rest need a proxy hedge.
- Time charter equivalent turns the $/t freight into $/day to compare with period hire.

## Prerequisites

- [[Freight]]
- [[Wet Tanker Classes]]

## Related concepts

- [[Baltic Route Codes]]
- [[Time Charter Equivalent]]
- [[Forward Freight Agreement]]
- [[Hedge Ratio]]: the proxy hedge for a route with no index.
- [[2020 Floating Storage]]

## Common misconceptions

- "WS100 is always the same price." It is the flat rate of that route, so it differs by route and by year.
- "Worldscale sets the freight." The market sets it; Worldscale only provides the scale.
- "A higher WS number this year than last means higher freight." Not if the flat rate changed.

## Sources

- Worked numbers from the lesson of 18 November 2026 (lesson 6.4).
- Worldscale Association, flat rate methodology, https://www.worldscale.co.uk
- S&P Global Platts, VLCC rate reports, September 2020.
